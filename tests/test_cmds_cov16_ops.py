"""Parity coverage batch 16 (parity scenarios 2600-2761): ls -noIntermediate, Unpublish Selection Transform, Lock /
Unlock Unpublished Attributes and lockNode of assets, keyframe -q -selected after selectKey -inTangent / -outTangent.
Values from Maya 2027.3."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _asset():
    a = cmds.polyCube(n="box")[0]
    c = cmds.polySphere(n="ball")[0]
    return a, c, cmds.container(n="asset1", addNode=[a, c])


def test_ls_no_intermediate():
    _new()
    cmds.polyCube(n="box")
    assert cmds.ls(type="mesh", noIntermediate=True) == ["boxShape"]
    assert cmds.ls(type="mesh", ni=True) == cmds.ls(type="mesh")


def test_unpublish_selection_transform():
    _new()
    a, _c, ct = _asset()
    cmds.select(a)
    cmds.PublishRootTransform()
    assert cmds.container(ct, q=True, publishAsRoot=True) == "box"
    cmds.select(a)
    cmds.UnpublishRootTransform()
    assert cmds.container(ct, q=True, publishAsRoot=True) is None                               # row 2617


def test_lock_unlock_unpublished_attributes():
    _new()
    a, _c, ct = _asset()
    cmds.select(ct)
    cmds.LockContainer()
    assert cmds.lockNode(ct, q=True, lock=True) == [True]                                       # row 2614
    assert [cmds.getAttr(a + "." + x, lock=True) for x in ("tx", "ry", "sz")] == [True, True, True]
    assert cmds.getAttr(ct + ".blackBox") is False
    cmds.select(ct)
    cmds.UnlockContainer()
    assert cmds.lockNode(ct, q=True, lock=True) == [False]                                      # row 2615
    assert [cmds.getAttr(a + "." + x, lock=True) for x in ("tx", "ry", "sz")] == [False, False, False]


def test_keyframe_selected_tangents():
    _new()
    b = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (10, 5), (20, 2)):
        cmds.setKeyframe(b, attribute="tx", t=t, v=v)
    cmds.selectKey(b + "_translateX", time=(10, 10), inTangent=True)
    assert cmds.keyframe(q=True, selected=True, timeChange=True) == [10.0]                       # row 2748
    cmds.selectKey(b + "_translateX", time=(20, 20), outTangent=True)
    assert cmds.keyframe(q=True, selected=True, indexValue=True) == [2]                          # row 2749
