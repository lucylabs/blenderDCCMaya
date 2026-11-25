"""Parity round 13a: Display > Hide / Show by type, ``plane``, Playback > Select Next / Previous Key, more Heads Up
Display toggles, Hide Intermediate Objects with the deformed object selected, ``clip -paste`` after a named copy.
Values from GUI Maya 2027.3 (parity 2014, 2043, 2245-2264, 2338-2350)."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def test_hide_show_by_type():
    _new()
    s = cmds.polySphere(n="ball")[0]
    sc = cmds.sculpt(s, n="sc1")
    p3d = cmds.shadingNode("place3dTexture", asUtility=True, n="p3d")
    cpl = cmds.plane(n="cpl")
    assert cmds.getAttr(cpl + ".scale") == [(0.5, 0.5, 1.0)]
    assert cmds.ls(sl=True) == ["cpl"]
    ctl = cmds.circle(n="ctl")[0]
    cmds.controller(ctl)
    fol = cmds.listRelatives(cmds.createNode("follicle"), parent=True)[0]
    pairs = (("SculptObjects", sc[1]), ("TexturePlacements", p3d), ("Planes", cpl), ("Controllers", ctl),
             ("Follicles", fol))
    for kind, node in pairs:
        getattr(cmds, "Hide" + kind)()
        assert not cmds.getAttr(node + ".visibility"), kind
    assert cmds.getAttr(sc[2] + ".visibility")            # the stretch origin stays
    assert cmds.getAttr(s + ".visibility")
    assert fol not in (cmds.ls(sl=True) or [])
    for kind, node in pairs:
        getattr(cmds, "Show" + kind)()
        assert cmds.getAttr(node + ".visibility"), kind


def test_smooth_skin_influences_leave_joints():
    _new()
    cmds.select(clear=True)
    j1 = cmds.joint(p=(0, 0, 0), n="j1")
    cmds.joint(p=(0, 3, 0), n="j2")
    m = cmds.polyCylinder(n="arm", h=6, sy=6)[0]
    cmds.move(0, 3, 0, m)
    cmds.skinCluster(j1, "j2", m)
    cmds.HideSmoothSkinInfluences()
    assert cmds.getAttr(j1 + ".visibility") and cmds.getAttr("j2.visibility")


def test_select_next_previous_key_wraps():
    for cmd, want in (("SelectNextKey", 1.0), ("SelectPreviousKey", 15.0)):
        _new()
        b = cmds.polyCube(n="box")[0]
        for t, v in ((1, 0), (5, 3), (10, 1), (15, 4), (20, 6)):
            cmds.setKeyframe(b, at="tx", t=t, v=v)
        cmds.currentTime(7)
        getattr(cmds, cmd)()
        assert cmds.currentTime(q=True) == want, cmd
        assert cmds.keyframe(b, q=True, sl=True, tc=True) == [want]


def test_hud_toggles():
    _new()
    for cmd, var in (("ToggleAnimationDetails", "animationDetailsVisibility"),
                     ("ToggleViewportRenderer", "viewportRendererVisibility")):
        before = cmds.optionVar(q=var)
        getattr(cmds, cmd)()
        assert cmds.optionVar(q=var) == (0 if before else 1)
        getattr(cmds, cmd)()
        assert cmds.optionVar(q=var) == before


def test_hide_intermediate_with_deformed_object_selected():
    _new()
    b = cmds.polyCube(n="box")[0]
    cmds.nonLinear(b, type="bend")
    cmds.select(b)
    cmds.DisplayIntermediateObjects()
    cmds.select(b)
    cmds.HideIntermediateObjects()
    assert cmds.getAttr("boxShapeOrig.intermediateObject") is False
    cmds.select("boxShapeOrig")
    cmds.HideIntermediateObjects()
    assert "boxShapeOrig" not in (cmds.listRelatives(b, shapes=True, noIntermediate=True) or [])


def test_clip_paste_after_named_copy():
    _new()
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (24, 10)):
        cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    ch = cmds.character(c + ".translateX", n="char1")
    cl = cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
    sched = cmds.character(ch, q=True, scheduler=True)
    cmds.clip(ch, copy=True, name=cl[0])
    cmds.clip(ch, paste=True, startTime=30)
    assert len(cmds.clipSchedule(sched, q=True)) == 1
