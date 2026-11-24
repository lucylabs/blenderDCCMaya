"""maya.cmds look-alike: selectKey / keyframe -selected, bufferCurve, clip (Trax), keyTangent -g defaults (Auto Ease /
Mix / Custom, Flat, -wt) and filterCurve keySync on plugs (command_line/cmds_key_ops2.py, cmds_anim*.py). Expected
values are Maya 2027's (parity goldens 1416-1434, 1495, 1497)."""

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


def _keys(c, at="translateY", keys=((1, 0), (8, 10), (16, 10.5), (24, 0))):
    for t, v in keys:
        cmds.setKeyframe(c, attribute=at, t=t, v=v)


def test_select_key_and_keyframe_selected():
    _new()
    c = cmds.polyCube(n="box")[0]
    _keys(c, "translateX", ((1, 0), (4.5, 2), (8, 4), (10.25, 1)))
    assert cmds.selectKey(c, attribute="translateX", unsnappedKeys=True) == 2
    assert _close(cmds.keyframe(c, attribute="translateX", q=True, selected=True, timeChange=True), [4.5, 10.25])
    cmds.selectKey(c, attribute="translateX", t=(1, 1), add=True)
    assert _close(cmds.keyframe(q=True, selected=True, timeChange=True), [1, 4.5, 10.25])
    cmds.selectKey(c, attribute="translateX", t=(4.5, 4.5), rm=True)
    assert _close(cmds.keyframe(q=True, selected=True, timeChange=True), [1, 10.25])
    cmds.selectKey("box_translateX", t=(8, 8))          # animCurve name, replace
    assert _close(cmds.keyframe(q=True, sl=True, tc=True), [8])
    cmds.selectKey(clear=True)
    assert cmds.keyframe(q=True, sl=True, tc=True) is None


def test_buffer_curve_snapshot_swap():
    _new()
    c = cmds.polyCube(n="box")[0]
    _keys(c)
    cmds.selectKey(c, attribute="translateY")
    assert cmds.bufferCurve(animation="keys", overwrite=True) == 1
    assert cmds.bufferCurve(c + ".translateY", q=True, exists=True) is True
    cmds.keyframe(c, attribute="translateY", t=(8, 8), absolute=True, valueChange=20)
    assert cmds.bufferCurve(animation="keys", overwrite=False) == 0     # a buffer exists: kept
    cmds.bufferCurve(animation="keys", swap=True)
    assert _close(cmds.keyframe(c, attribute="translateY", q=True, valueChange=True), [0, 10, 10.5, 0])
    cmds.bufferCurve(c, animation="objects", swap=True)
    assert _close(cmds.keyframe(c, attribute="translateY", q=True, valueChange=True), [0, 20, 10.5, 0])


def test_default_tangents_auto_variants_flat_and_weighted():
    for kind in ("autoease", "automix", "autocustom"):
        _new()
        cmds.keyTangent(g=True, inTangentType=kind, outTangentType=kind)
        assert cmds.keyTangent(g=True, q=True, inTangentType=True) == [kind]
        c = cmds.polyCube(n="box")[0]
        _keys(c)
        assert cmds.keyTangent(c, attribute="translateY", q=True, inTangentType=True) == [kind] * 4
        assert cmds.keyTangent(c, attribute="translateY", q=True, outTangentType=True) == [kind] * 4
        assert _close(cmds.getAttr(c + ".translateY", time=6), 7.8262)
    _new()
    cmds.keyTangent(g=True, inTangentType="flat", outTangentType="auto")
    c = cmds.polyCube(n="box")[0]
    _keys(c)
    assert cmds.keyTangent(c, attribute="translateY", q=True, inTangentType=True) == ["flat"] * 4
    assert cmds.keyTangent(c, attribute="translateY", q=True, outTangentType=True) == ["auto"] * 4
    assert _close([cmds.getAttr(c + ".translateY", time=t) for t in (3, 6, 20)], [1.9825, 8.0175, 5.25])
    cmds.keyTangent(g=True, inTangentType="auto", outTangentType="auto", weightedTangents=True)
    assert cmds.keyTangent(g=True, q=True, weightedTangents=True) == [True]
    c = cmds.polyCube(n="box2")[0]
    _keys(c)
    assert cmds.keyTangent(c, attribute="translateY", q=True, weightedTangents=True) == [True]
    assert _close(cmds.getAttr(c + ".translateY", time=6), 7.8262)
    cmds.keyTangent(g=True, weightedTangents=False)


def test_filter_curve_key_sync_on_plugs():
    _new()
    c = cmds.polyCube(n="box")[0]
    _keys(c, "translateX", ((1, 0), (10, 5)))
    _keys(c, "translateY", ((5, 1), (15, 3)))
    cmds.filterCurve(c + ".translateX", c + ".translateY", filter="keySync")
    assert _close(cmds.keyframe(c, attribute="translateX", q=True, timeChange=True), [1, 5, 10, 15])
    assert _close(cmds.keyframe(c, attribute="translateX", q=True, valueChange=True), [0, 2.085, 5, 5])
    assert _close(cmds.keyframe(c, attribute="translateY", q=True, valueChange=True), [1, 1, 2, 3])
    assert _close(cmds.getAttr(c + ".translateX", time=7), 3.5111)


def test_clip_create_query_split_delete():
    _new()
    c = cmds.polyCube(n="box")[0]
    _keys(c, "translateX", ((1, 0), (24, 10)))
    ch = cmds.character(c + ".translateX", n="char1")
    assert cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True) == ["clip1"]
    assert cmds.clip(q=True, allClips=True) == ["clip1", "clip1Source"]
    assert cmds.clip(q=True, allSourceClips=True) == ["clip1Source"]
    assert cmds.clip("clip1", q=True, sourceClip=True) == "clip1Source"
    assert _close(cmds.getAttr(c + ".translateX", time=12), 4.6741)
    v18 = cmds.getAttr(c + ".translateX", time=18)
    assert cmds.clip("clip1", e=True, split=12) == ["clip2"]
    assert _close(cmds.clip("clip2", q=True, startTime=True), 12)
    assert _close(cmds.getAttr(c + ".translateX", time=18), v18)        # the split keeps the animation
    cmds.clip("clip2", rm=True)
    assert cmds.clip(q=True, allClips=True) == ["clip1", "clip1Source"]
