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


def test_plug_selection_add_combination_and_deselect():
    import bpy
    base, bs = _scene()
    cmds.select(bs + ".t0", bs + ".t1")
    assert cmds.ls(sl=True) == ["bs.t0", "bs.t1"]
    cmds.AddCombinationTarget()                     # row 3005 (GUI Maya): no Shape Editor picks, no drivers
    alias = cmds.aliasAttr(bs, q=True)
    assert alias == ['t0', 'weight[0]', 't1', 'weight[1]', 't2', 'weight[2]', 'base1', 'weight[3]']
    cmds.setAttr(bs + ".w[0]", 1)
    cmds.setAttr(bs + ".w[1]", 1)
    assert round(cmds.getAttr(bs + ".w[3]"), 4) == 0.0
    assert cmds.ls(sl=True) == ["bs.t0", "bs.t1"]
    bpy.context.window_manager.allset_se_picked = "bs/t0\tt1"        # picked in the Shape Editor: driven
    cmds.AddCombinationTarget()
    cmds.setAttr(bs + ".w[1]", 0.5)
    assert round(cmds.getAttr(bs + ".w[4]"), 4) == 0.5
    cmds.select(base, bs)
    cmds.ShapeEditorSelectNone()
    assert cmds.ls(sl=True) == []


def test_orient_shells_turns_counter_clockwise_and_cut_uv_ids():
    _new()
    p = cmds.polyPlane(n="pl", w=2, h=1, sx=2, sy=1)[0]
    cmds.polyProjection(p + ".f[*]", type="Planar", md="y")
    cmds.polyMapCut(p + ".e[3]")            # Maya keeps the projection's UV ids; the cut's new UVs come last
    uv = [[round(v, 3) for v in cmds.polyEditUV(p + ".map[%d]" % i, q=True)] for i in range(8)]
    assert [uv[i] for i in (0, 3, 4, 5)] == [[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]]
    assert all(abs(a - b) < 1e-3 for i, q in ((1, [0.5, 0.0]), (2, [0.5, 1.0]), (6, [0.5, 0.0]), (7, [0.5, 1.0]))
               for a, b in zip(uv[i], q))
    sh = cmds.polyListComponentConversion(p + ".f[1]", toUV=True)
    assert sorted(cmds.ls(sh, fl=True)) == ["pl.map[2]", "pl.map[4]", "pl.map[5]", "pl.map[6]"]
    cmds.polyEditUV(sh, scaleU=0.5, scaleV=0.8, pivotU=0.75, pivotV=0.5)
    cmds.polyEditUV(sh, rotation=True, angle=30, pivotU=0.75, pivotV=0.5)
    cmds.select(p + ".map[*]")
    cmds.UVOrientShells()                   # row 3000: 30 degrees off turns 60 degrees on (the long side along U)
    us = [cmds.polyEditUV(p + ".map[%d]" % i, q=True)[0] for i in (2, 4, 5, 6)]
    assert abs(max(us) - min(us) - 0.8) < 1e-3
