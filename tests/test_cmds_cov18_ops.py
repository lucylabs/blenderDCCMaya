"""Parity coverage batch 18 (parity scenarios 2900-2922): Graph Editor / Dope Sheet Ripple Delete, Redundant Keys,
Offset Keys; Trax Split, Merge, Cut / Copy / Paste, Activate Keys, Time Warp, Merge Cache Clips; Maya tangents on
a clip's source curves. Values from Maya 2027.3."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _keys():
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (5, 4), (10, 4), (15, 4), (20, 9), (25, 2), (30, 2), (35, 2)):
        cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    for t, v in ((1, 1), (10, 1), (20, 1), (30, 5)):
        cmds.setKeyframe(c, attribute="translateY", t=t, v=v)
    cmds.select(c)
    cmds.selectKey(clear=True)
    return c


def _times(c, a="translateX"):
    return [round(t, 4) for t in cmds.keyframe(c, attribute=a, q=True, timeChange=True)]


def _values(c, a="translateX"):
    return [round(v, 4) for v in cmds.keyframe(c, attribute=a, q=True, valueChange=True)]


def test_ripple_delete():
    _new()
    c = _keys()
    cmds.selectKey(c, attribute="translateX", t=(5, 20), add=True)
    cmds.selectKey(c, attribute="translateY", t=(10, 10), add=True)
    assert cmds.pythonRunTimeCommand("animcurve_tools.cmd.grapheditor.rippledelete", "0") == 1
    # Maya: 1, 5, 5 + one tick, 10, 15, 20 (Blender merges keys closer than 0.01 frame)            # row 2900
    assert _times(c) == [1.0, 5.0, 5.0101, 10.0, 15.0, 20.0]
    assert _values(c) == [0.0, 4.0, 9.0, 2.0, 2.0, 2.0]
    assert _values(c, "translateY") == [1.0, 1.0, 1.0, 5.0]
    assert [round(t, 4) for t in cmds.keyframe(c, attribute="translateX", q=True, selected=True, timeChange=True)] \
        == [5.0101]
    assert round(cmds.getAttr(c + ".translateX", time=4), 2) == 3.37                          # the left side's shape


def test_ripple_delete_whole_curve_and_nothing_picked():
    _new()
    c = _keys()
    cmds.selectKey(c, attribute="translateY", t=(1, 30))
    cmds.pythonRunTimeCommand("animcurve_tools.cmd.dopesheet.rippledelete", "0")
    assert _times(c, "translateY") == [1.0, 10.0, 20.0, 30.0]                 # Maya: "would remove all keys"
    cmds.selectKey(clear=True)
    try:
        cmds.pythonRunTimeCommand("animcurve_tools.cmd.dopesheet.rippledelete", "0")
    except RuntimeError:
        pass
    else:
        raise AssertionError("no selected keys must be an error")


def test_redundant_keys():
    _new()
    c = _keys()
    cmds.selectKey(c, attribute="translateX", t=(1, 35))
    cmds.selectKey(c, attribute="translateY", t=(1, 30), add=True)
    cmds.pythonRunTimeCommand("animcurve_tools.cmd.grapheditor.removeredundantkeys", "0")
    assert _times(c) == [1.0, 5.0, 15.0, 20.0, 25.0, 35.0]                                       # row 2901
    assert _times(c, "translateY") == [1.0, 20.0, 30.0]


def test_offset_keys():
    _new()
    c = _keys()
    cmds.selectKey(c, attribute="translateX", t=(5, 15))
    cmds.pythonRunTimeCommandWithArgs("animcurve_tools.cmd.offsetcurves", "0",
                                      '"commandMode=animcurve_utilities.eCommandMode.kDopeSheet"')
    assert _times(c) == [1.0, 6.0, 11.0, 16.0, 20.0, 25.0, 30.0, 35.0]
    cmds.selectKey(c, attribute="translateX", t=(30, 35))
    cmds.selectKey(c, attribute="translateY", t=(30, 30), add=True)
    cmds.pythonRunTimeCommandWithArgs("animcurve_tools.cmd.offsetcurves", "0",
                                      '"commandMode=animcurve_utilities.eCommandMode.kDopeSheet"')
    assert _times(c)[-2:] == [31.0, 36.0] and _times(c, "translateY")[-1] == 31.0


def test_offset_keys_blocked_and_clamp():
    _new()
    c = _keys()
    cmds.selectKey(c, attribute="translateX", t=(5, 15))
    cmds.selectKey(c, attribute="translateY", t=(20, 20), add=True)
    try:                                    # tx's key 20 / ty's key 10 sit inside the picked block (rows 2904-2905)
        cmds.pythonRunTimeCommandWithArgs("animcurve_tools.cmd.offsetcurves", "0",
                                          '"commandMode=animcurve_utilities.eCommandMode.kGraphEditor"')
        raise AssertionError("expected an error")
    except RuntimeError:
        pass
    assert _times(c) == [1.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 35.0]
    assert _times(c, "translateY") == [1.0, 10.0, 20.0, 30.0]
    cmds.selectKey(c, attribute="translateX", t=(5, 20))
    assert cmds.pythonRunTimeCommand("animcurve_tools.cmd.clampcurves", "0") == 1               # row 2906
    assert _values(c) == [0.0, 0.0, 0.0, 0.0, 0.0, 2.0, 2.0, 2.0]
    assert _values(c, "translateY") == [1.0, 1.0, 1.0, 5.0]


def _trax(two=False):
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (12, 6), (24, 10)):
        cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    ch = cmds.character(c + ".translateX", n="char1")
    cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
    sched = cmds.character(ch, q=True, scheduler=True)
    if two:
        cmds.clipSchedule(sched, instance="clip1Source", start=30, track=1)
    return c, ch, cl, sched


def test_clip_source_keeps_maya_tangents():
    _new()
    c, _ch, _cl, _s = _trax()
    assert round(cmds.getAttr(c + ".translateX", time=6), 3) == 2.053                            # Maya Auto


def test_split_cut_select():
    _new()
    c, _ch, cl, sched = _trax(two=True)
    assert sorted(cmds.clip(q=True, allClips=True)) == ["clip1", "clip1Source", "clip2"]       # (no clip2.001)
    cmds.currentTime(12)
    cmds.select(cl)
    assert cmds.ls(sl=True) == ["clip1"] and cmds.nodeType("clip1") == "animClip"
    cmds.performSplitClip("0", "clipEditorPanel1ClipEditor")
    assert cmds.ls(sl=True) == ["clip1Start"]                                                    # row 2908
    assert sorted(cmds.clipSchedule(sched, q=True)) == [
        "clip1End,2,12.000000,12.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n",
        "clip1Start,0,1.000000,1.000000,12.000000,1.000000,0.000000,0.000000,0.000000\n",
        "clip2,1,30.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n"]
    cmds.select("clip1Start")
    cmds.doCutClipArgList("1", "{", '"clipEditorPanel1ClipEditor"', "}")
    assert [line.split(",")[:2] for line in sorted(cmds.clipSchedule(sched, q=True))] == [
        ["clip1End", "2"], ["clip2", "1"]]
    assert cmds.ls(sl=True) == []


def test_copy_paste_and_activate():
    _new()
    c, ch, cl, sched = _trax()
    cmds.select(cl)
    cmds.doCopyClipArgList("1", "{", '"clipEditorPanel1ClipEditor"', "}")
    cmds.select(ch)
    assert cmds.performPasteClip("0") == "clip3"                                                 # row 2920
    assert sorted(cmds.clip(q=True, allClips=True)) == ["clip1", "clip3", "clip3Source"]
    assert [line.split(",")[:3] for line in cmds.clipSchedule(sched, q=True)] == [
        ["clip1", "0", "1.000000"], ["clip3", "1", "1.000000"]]
    cmds.select("clip1")
    cmds.doActivateClipArgList("1", "{", '"clipEditorPanel1ClipEditor","2"}')
    assert cmds.clip(ch, q=True, active=True) == "clip3Source"
    cmds.doActivateClipArgList("1", "{", '"clipEditorPanel1ClipEditor","2"}')
    assert cmds.clip(ch, q=True, active=True) is None


def test_time_warp():
    _new()
    c, _ch, cl, _s = _trax()
    cmds.select(cl)
    assert cmds.performCreateClipTimeWarp("0", "clipEditorPanel1ClipEditor") == ["clip1_timeWarp"]
    assert cmds.ls(type="animCurve") == ["box_translateX", "clip1_timeWarp"]                      # row 2918
    assert cmds.keyframe("clip1_timeWarp", q=True, valueChange=True) == [0.0, 100.0]
    assert round(cmds.getAttr(c + ".translateX", time=6), 3) == 0.732


def test_merge_clips():
    _new()
    c, _ch, _cl, sched = _trax(two=True)
    cmds.select("clip1", "clip2")
    assert cmds.performBakeClip("0", "clipEditorPanel1ClipEditor") == "mergedClip1"
    assert sorted(cmds.clip(q=True, allClips=True)) == ["clip1Source", "mergedClip", "mergedClip1"]
    assert [line.split(",")[:5] for line in cmds.clipSchedule(sched, q=True)] == [
        ["mergedClip1", "2", "1.000000", "1.000000", "53.000000"]]                                # row 2909
    assert cmds.ls(type="animCurve") == ["animCurveTL1", "box_translateX"]
    assert round(cmds.getAttr(c + ".translateX", time=12), 3) == 6.0


def test_merge_cache_clips():
    import os
    import tempfile
    _new()
    cache = tempfile.mkdtemp(prefix="cov18_cache_")
    keep = cmds.workspace(fileRuleEntry="fileCache")
    cmds.workspace(fileRule=["fileCache", cache])
    try:
        cmds.playbackOptions(min=1, max=3, animationStartTime=1, animationEndTime=3)
        b = cmds.polyCube(n="box")[0]
        cmds.setKeyframe(b, attribute="translateX", t=1, v=0)
        cmds.setKeyframe(b, attribute="translateX", t=3, v=2)
        cmds.select(b)
        cmds.geometryCache()
        cmds.select(b)
        cmds.geometryCache()
        assert cmds.ls(type="historySwitch") == ["cacheSwitch1"]                                 # row 2922
        assert cmds.ls(type="cacheBlend") == ["cacheBlend1"]
        cmds.select(sorted(cmds.ls(type="cacheFile")))
        assert cmds.performMergeCacheClip("0", "clipEditorPanel1ClipEditor") == "mergedClipCache1"
        files = sorted(cmds.ls(type="cacheFile"))
        assert files == ["boxShapeCache1", "boxShapeCache2", "mergedClipCache1"]
        assert [cmds.getAttr(n + ".enable") for n in files] == [False, False, True]
        assert cmds.getAttr("mergedClipCache1.cacheName") == "mergedClip"
        assert any(f.startswith("mergedClip") for _d, _s, fs in os.walk(cache) for f in fs)
    finally:
        cmds.workspace(fileRule=["fileCache", keep])
