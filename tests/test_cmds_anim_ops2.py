"""maya.cmds look-alike: animLayer, character, filterCurve, snapKey, keyframe -option over and listConnections
-type animCurve (command_line/cmds_anim_ops2.py). Expected values are Maya 2027's (parity goldens 560-598)."""

from importlib import import_module

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _close(a, b, tol=1e-3):
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(_close(x, y, tol) for x, y in zip(a, b))
    return abs(a - b) < tol


def test_euler_filter_unrolls_and_flips():
    _new()
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (5, 170), (10, -170), (15, -10)):
        cmds.setKeyframe(c, attribute="rotateX", t=t, v=v)
    cmds.filterCurve(c)
    assert _close(cmds.keyframe(c, attribute="rotateX", q=True, valueChange=True), [0, 170, 190, 350])
    assert cmds.listConnections(c + ".rotateX", type="animCurve") == ["box_rotateX"]
    _new()
    c = cmds.polyCube(n="box")[0]
    for t, (x, y, z) in ((1, (0, 10, 0)), (5, (0, 80, 0)), (10, (180, 100, 180)), (15, (180, 170, 180))):
        for a, v in (("rotateX", x), ("rotateY", y), ("rotateZ", z)):
            cmds.setKeyframe(c, attribute=a, t=t, v=v)
    cmds.filterCurve(c)
    assert _close(cmds.keyframe(c, attribute="rotateY", q=True, valueChange=True), [10, 80, 80, 10], 1e-2)
    assert _close(cmds.keyframe(c, attribute="rotateX", q=True, valueChange=True), [0, 0, 0, 0], 1e-2)


def test_snap_key_and_keyframe_over():
    _new()
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0.3), (4, 1.74), (9, -0.8)):
        cmds.setKeyframe(c, attribute="translateZ", t=t, v=v)
    cmds.snapKey(c, attribute="translateZ", valueMultiple=0.5, timeMultiple=2)
    assert _close(cmds.keyframe(c, attribute="translateZ", q=True, timeChange=True), [2, 4, 10])
    assert _close(cmds.keyframe(c, attribute="translateZ", q=True, valueChange=True), [0.5, 1.5, -1.0])
    for t, v in ((1, 0), (5, 4), (10, 2), (15, 6)):
        cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
    cmds.keyframe(c, attribute="translateY", edit=True, time=(5, 5), relative=True, timeChange=5, option="over")
    assert _close(cmds.keyframe(c, attribute="translateY", q=True, timeChange=True), [1, 10, 10, 15])
    assert _close(cmds.keyframe(c, attribute="translateY", q=True, valueChange=True), [0, 4, 2, 6])


def test_anim_layers():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(c, attribute="translateX", t=1, v=1)
    cmds.select(c)
    lay = cmds.animLayer("layerA", addSelectedObjects=True)
    assert lay == "layerA" and cmds.nodeType(lay) == "animLayer"
    assert cmds.animLayer(q=True, root=True) == "BaseAnimation"
    assert cmds.animLayer("BaseAnimation", q=True, children=True) == ["layerA"]
    assert cmds.animLayer([c + ".translateX"], q=True, affectedLayers=True) == ["layerA", "BaseAnimation"]
    assert c + ".visibility" in cmds.animLayer(lay, q=True, attribute=True)
    cmds.setKeyframe(c, attribute="translateX", t=1, v=4, animLayer=lay)
    cmds.currentTime(1)
    assert _close(cmds.getAttr(c + ".translateX"), 4.0)
    cmds.animLayer(lay, edit=True, weight=0.5)
    cmds.currentTime(1)
    assert _close(cmds.getAttr(c + ".translateX"), 2.5)
    cmds.animLayer(lay, edit=True, mute=True)
    cmds.currentTime(1)
    assert _close(cmds.getAttr(c + ".translateX"), 1.0)


def test_anim_layer_override():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(c, attribute="translateZ", t=1, v=3)
    cmds.select(c)
    lay = cmds.animLayer("layerA", override=True, addSelectedObjects=True)
    cmds.setKeyframe(c, attribute="translateZ", t=1, v=7, animLayer=lay)
    cmds.animLayer(lay, edit=True, weight=0.25)
    cmds.currentTime(1)
    assert _close(cmds.getAttr(c + ".translateZ"), 4.0)
    assert cmds.animLayer(lay, q=True, override=True) is True


def test_character_sets():
    _new()
    c = cmds.polyCube(n="box")[0]
    ch = cmds.character(c, name="hero", excludeScale=True, excludeVisibility=True)
    assert ch == "hero" and cmds.nodeType(ch) == "character"
    assert sorted(cmds.character(ch, q=True)) == ["box.rotateX", "box.rotateY", "box.rotateZ", "box.translateX",
                                                   "box.translateY", "box.translateZ"]
    _new()
    c = cmds.polyCube(n="box")[0]
    ch = cmds.character(c + ".translateX", c + ".translateY", c + ".rotateY", name="hero")
    cmds.currentTime(1)
    cmds.setKeyframe(ch)
    cmds.currentTime(10)
    cmds.setKeyframe(ch)
    assert sorted(cmds.keyframe(c, q=True, name=True)) == ["hero_box_rotateY", "hero_box_translateX",
                                                           "hero_box_translateY"]
    assert cmds.keyframe(ch, q=True, keyframeCount=True) == 6
    cmds.character(c + ".translateX", remove=ch)
    assert sorted(cmds.character(ch, q=True)) == ["box.rotateY", "box.translateY"]
