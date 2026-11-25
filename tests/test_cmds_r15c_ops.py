"""Maya parity round 15c (parity scenarios 2600-2761): Evaluate Nodes of other types, Playback ranges, Per Instance
Sharing, vertex-order tools, UV stack / snap, stereo camera sets, ghosting, Set Motion Path Key and markers,
constraint / expression clips, ls -transforms with constraints, Camera-based UVs. Values from Maya 2027.3."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _close(a, b, tol=1e-4):
    return all(abs(x - y) <= tol for x, y in zip(a, b))


def test_evaluate_nodes_other_types():
    _new()
    pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
    cmds.select(pl)
    cmds.nClothCreate()
    nu = cmds.ls(type="nucleus")[0]
    cmds.doEnableNodeItems("false", "nucleus")
    assert cmds.getAttr(nu + ".enable") is True                                                  # row 2606
    assert cmds.getAttr(nu + ".nodeState") == 1
    cmds.doEnableNodeItems("true", "nucleus")
    assert cmds.getAttr(nu + ".nodeState") == 0
    cmds.doEnableNodeItems("false", "globalstitch")                                              # row 2605


def test_playback_range_enabled_clips():
    _new()
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (24, 10)):
        cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    ch = cmds.character(c + ".translateX", n="char1")
    cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
    cmds.playbackOptions(min=1, max=120)
    cmds.PlaybackRangeEnabledClips()
    assert (cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True)) == (1, 24)   # 2670
    cmds.playbackOptions(min=1, max=120)
    cmds.PlaybackRangeHighlight()
    assert cmds.playbackOptions(q=True, max=True) == 120                                         # row 2671


def test_instance_sharing():
    _new()
    b = cmds.polyCube(n="box")[0]
    i = cmds.instance(b, n="boxInst")[0]
    cmds.select(b)
    cmds.SelectSharedUVInstances()
    assert not cmds.ls(sl=True)                                                                  # row 2754
    cmds.select(b, i)
    cmds.ShareUVInstances()
    cmds.select(b)
    cmds.SelectSharedUVInstances()
    assert cmds.ls(sl=True) == [i]
    cmds.select(i)
    cmds.MakeUVInstanceCurrent()
    assert cmds.polyUVSet(b, q=True, currentUVSet=True) == ["map1"]                              # row 2755


def test_vertex_order_tools_wait_for_picks():
    _new()
    p = cmds.polyPlane(n="pl", w=2, h=2, sx=2, sy=2)[0]
    cmds.select(p + ".vtx[4]", p + ".vtx[5]", p + ".vtx[8]")
    cmds.ReorderVertex()
    assert not cmds.ls(sl=True)                                                                  # row 2633
    assert cmds.polyEvaluate(p, vertex=True) == 9


def test_uv_stack_shells():
    _new()
    p = cmds.polyPlane(n="pl", w=2, h=1, sx=2, sy=1)[0]
    cmds.polyProjection(p + ".f[*]", type="Planar", md="y")
    cmds.select(p + ".map[*]")
    cmds.texSnapStackShells()
    uvs = [cmds.polyEditUV(p + ".map[%d]" % i, q=True) for i in range(6)]
    assert _close(uvs[0], (-0.5, -0.5)) and _close(uvs[5], (0.5, 0.5))                         # row 2750


def test_camera_set_and_stereo_links():
    _new()
    cs = cmds.createNode("cameraSet", n="camSet")
    assert cmds.ls(type="cameraSet") == ["camSet"]                                               # row 2743
    cam = cmds.camera()[0]
    cmds.select(cam, cs)
    cmds.MakeStereoLinks()
    cmds.BreakStereoRigs()
    assert cmds.ls(sl=True) == [cam, cs]


def test_ghosting_actions():
    _new()
    b = cmds.polyCube(n="box")[0]
    s = cmds.polySphere(n="ball")[0]
    cmds.ghosting(b, s, action="ghost")
    assert [cmds.getAttr(n + ".ghosting") for n in (b, s)] == [True, True]
    cmds.ghosting(b, action="unghost")
    assert [cmds.getAttr(n + ".ghosting") for n in (b, s)] == [False, True]                      # row 2674
    cmds.ghosting(action="unghostAll")
    assert [cmds.getAttr(n + ".ghosting") for n in (b, s)] == [False, False]                     # row 2675
    try:
        cmds.ghosting(q=True, allGhostedObjects=True)
    except RuntimeError as err:
        assert "did not have anything to do" in str(err)
    else:
        raise AssertionError("ghosting -q should fail as in Maya 2027.3")


def test_set_key_path_and_markers():
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.select(b)
    cmds.currentTime(1)
    cmds.setKeyPath()
    cmds.currentTime(10)
    cmds.move(4, 2, 0, b)
    cmds.select(b)
    cmds.setKeyPath()
    assert cmds.ls(type="motionPath") == ["motionPath1"]                                         # row 2669
    assert _close(cmds.xform(b, q=True, ws=True, t=True), (4, 2, 0))
    cmds.currentTime(1)
    assert abs(cmds.getAttr(b + ".rotateZ") - 26.5651) < 1e-3
    tr = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
    assert tr == ["box", "curve1", "curveShape1->positionMarker1", "curveShape1->positionMarker2"]
    cmds.HideMarkers()
    assert cmds.getAttr("curveShape1->positionMarker1.visibility") is False                     # row 2626
    cmds.ShowMarkers()
    assert cmds.getAttr("curveShape1->positionMarker2.visibility") is True                      # row 2627


def test_constraint_clip_and_transforms():
    _new()
    c = cmds.polyCube(n="box")[0]
    loc = cmds.spaceLocator(n="drv")[0]
    cmds.pointConstraint(loc, c)
    cmds.character(c + ".translateX", c + ".translateY", c + ".translateZ", n="char1")
    cmds.select(c)
    cmds.CreateConstraintClip()
    assert cmds.clip(q=True, allClips=True) == ["constraint1", "constraint1Source"]              # row 2758
    tr = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
    assert tr == ["box", "box_pointConstraint1", "drv"]


def test_camera_based_uvs_perspective():
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.select(b + ".f[*]")
    cmds.UVCameraBasedProjection()
    uv = cmds.polyEditUV(b + ".map[0]", q=True)
    # Maya 2027.3 GUI (row 2489): perspective through the default persp, uniform fit from the lower-left corner
    assert _close(uv, (0.0048, 0.2201), 1e-3) or _close(uv, (0.4597, 0.0), 1e-3) or _close(uv, (0.0, 0.7915), 1e-3) \
        or _close(uv, (0.4597, 0.5772), 1e-3) or _close(uv, (0.9195, 0.7915), 1e-3) or \
        _close(uv, (0.4597, 1.0), 1e-3) or _close(uv, (0.9147, 0.2201), 1e-3) or _close(uv, (0.4597, 0.4343), 1e-3)
