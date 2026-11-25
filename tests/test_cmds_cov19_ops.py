"""Parity coverage batch 19: Shape Editor > Shapes > Merge Targets (blendShape -mergeSource / -mergeTarget), target
picks by plug, Add Combination Target, Deselect All. Values from Maya 2027.3."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _scene():
    _new()
    base = cmds.polyCube(n="base")[0]
    ts = []
    for i, (x, y) in enumerate(((0, 0.5), (0.5, 0), (0.3, 0.3))):
        t = cmds.duplicate(base, n="t%d" % i)[0]
        cmds.move(x, y, 0, t + ".vtx[%d]" % (3 + i), r=True)
        ts.append(t)
    bs = cmds.blendShape(ts, base, n="bs")[0]
    cmds.delete(ts)
    return base, bs


def _shapes(base, bs):
    def one(i):
        for j in range(3):
            cmds.setAttr(bs + ".w[%d]" % j, 1 if j == i else 0)
        return [[round(c, 4) for c in cmds.pointPosition(base + ".vtx[%d]" % v)] for v in (3, 4, 5)]
    return [one(i) for i in range(3)]


def test_merge_targets_weighted_sum():
    base, bs = _scene()
    cmds.setAttr(bs + ".w[0]", 0.5)
    cmds.setAttr(bs + ".w[1]", 0.25)
    cmds.setAttr(bs + ".w[2]", 0.75)
    cmds.blendShape(bs, e=True, mergeSource=[1, 2], mergeTarget=1)                                 # row 3004
    assert [round(cmds.getAttr(bs + ".w[%d]" % j), 4) for j in range(3)] == [0.5, 0.25, 0.75]
    assert _shapes(base, bs)[1] == [[0.5, 0.5, 0.5], [-0.375, 0.5, -0.5], [0.725, 0.725, -0.5]]


def test_merge_targets_into_other_keeps_own_delta():
    base, bs = _scene()
    cmds.setAttr(bs + ".w[0]", 1)
    cmds.setAttr(bs + ".w[1]", 0.25)
    cmds.blendShape(bs, e=True, mergeSource=[0, 2], mergeTarget=1)                                 # row 3003
    assert _shapes(base, bs)[1] == [[0.5, 1.0, 0.5], [0.0, 0.5, -0.5], [0.5, 0.5, -0.5]]
    cmds.blendShape(bs, e=True, mergeSource=[0, 1], mergeTarget=7)             # no target 7: nothing changes
    assert _shapes(base, bs)[0] == [[0.5, 1.0, 0.5], [-0.5, 0.5, -0.5], [0.5, 0.5, -0.5]]


def test_pick_by_plug_add_combination_and_deselect():
    base, bs = _scene()
    cmds.select(bs + ".t0", bs + ".t1")
    cmds.AddCombinationTarget()
    alias = cmds.aliasAttr(bs, q=True)
    assert len(alias) == 8 and alias[:6] == ['t0', 'weight[0]', 't1', 'weight[1]', 't2', 'weight[2]']
    cmds.setAttr(bs + ".w[0]", 1)
    cmds.setAttr(bs + ".w[1]", 0.5)
    assert round(cmds.getAttr(bs + ".w[3]"), 4) == 0.5
    cmds.select(base, bs)
    cmds.ShapeEditorSelectNone()
    assert cmds.ls(sl=True) == []
