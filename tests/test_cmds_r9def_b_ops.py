"""Parity round 9, part b (parity scenarios 1643-1710): Bezier tangent CVs, circular arc nodes, Trax clipSchedule,
time warp, Set Range to Start/End, Evaluate Nodes > Expressions, rotationInterpolation. Values from Maya 2027.3."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _close(a, b, tol=1e-4):
    return all(abs(x - y) < tol for x, y in zip(a, b))


def _bezier():
    return cmds.curve(n="bz", bezier=True, d=3,
                      p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0), (4, -2, 0), (5, -2, 0), (6, 0, 0)])


def _cvs(crv):
    return [cmds.pointPosition(crv + ".cv[%d]" % i) for i in range(7)]


def test_bezier_tangent_cvs():
    _new()
    crv = _bezier()
    cmds.select(crv + ".cv[3]")
    cmds.bezierAnchorPreset(preset=1)                                     # Bezier Corner (parity 1645)
    assert _close(_cvs(crv)[2], (2, 1, 0)) and _close(_cvs(crv)[4], (4, -1, 0))
    _new()
    crv = _bezier()
    cmds.move(0, 1, 0, crv + ".cv[4]", r=True)                            # cv[4] = the out tangent of anchor 1
    cvs = _cvs(crv)
    assert _close(cvs[4], (4, -1, 0)) and _close(cvs[2], (2, 1, 0))       # smooth, even: mirrored (parity 1646)
    _new()
    crv = _bezier()
    cmds.select(crv + ".cv[3]")
    cmds.bezierAnchorState(even=False)
    cmds.move(1, 0, 0, crv + ".cv[4]", r=True)
    cvs = _cvs(crv)
    assert _close(cvs[4], (5, -2, 0)) and _close(cvs[2], (1.4189, 1.5811, 0))   # uneven: length kept (1647)


def test_circular_arc_nodes():
    _new()
    arc = cmds.createNode("makeThreePointCircularArc", n="arc3")
    for a, p in (("pt1", (0, 0, 0)), ("pt2", (2, 2, 0)), ("pt3", (4, 0, 0))):
        cmds.setAttr(arc + "." + a, *p)
    shp = cmds.createNode("nurbsCurve", n="arcShape")
    cmds.connectAttr(arc + ".outputCurve", shp + ".create")
    assert bpy.data.objects.get("arc") is not None
    assert abs(cmds.arclen(shp) - 6.2829) < 1e-3                          # Maya 2027.3 (parity 1648)
    assert abs(cmds.getAttr(arc + ".radius") - 2.0) < 1e-6
    assert cmds.nodeType(arc) == "makeThreePointCircularArc"
    two = cmds.createNode("makeTwoPointCircularArc", n="arc2")
    cmds.setAttr(two + ".pt2", 4, 0, 0)
    cmds.setAttr(two + ".radius", 3)
    shp2 = cmds.createNode("nurbsCurve", n="arc2Shape")
    cmds.connectAttr(two + ".outputCurve", shp2 + ".create")
    assert abs(cmds.arclen(shp2) - 4.3784) < 1e-3                         # parity 1649


def _clip():
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (24, 10)):
        cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    ch = cmds.character(c + ".translateX", n="char1")
    cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
    return c, cmds.character(ch, q=True, scheduler=True)


def test_clip_schedule():
    _new()
    c, sched = _clip()
    cmds.clipSchedule(sched, ci=0, enable=False)
    assert cmds.clipSchedule(sched, q=True, ci=0, enable=True) is False
    assert cmds.getAttr(c + ".translateX", time=12) == 0                  # parity 1672
    cmds.clipSchedule(sched, ci=0, enable=True)
    cmds.clipSchedule(sched, e=True, ci=0, track=3)
    assert cmds.clipSchedule(sched, q=True, ci=0, track=True) == 3
    cmds.clipSchedule(sched, removeEmptyTracks=True)
    assert cmds.clipSchedule(sched, q=True, ci=0, track=True) == 1        # parity 1674
    cmds.clipSchedule(sched, instance="clip1Source", start=12, track=2)
    info = cmds.clipSchedule(sched, q=True)
    assert info[1] == "clip2,1,12.000000,1.000000,24.000000,1.000000,0.000000,0.000000,0.000000\n"
    cmds.clipSchedule(sched, blend=(0, 1))
    assert cmds.ls(type="animBlendInOut") == ["animBlendInOut1"]
    assert abs(cmds.getAttr(c + ".translateX", time=15) - 6.7213) < 1e-3  # clip1 + weight * clip2 (parity 1673)


def test_time_warp_and_runtime_commands():
    _new()
    cmds.polyCube(n="box")
    cmds.AddTimeWarp()
    assert cmds.getAttr("time1.enableTimewarp") is True
    assert cmds.listConnections("time1.timewarpIn_Raw") == ["timewarp"]
    assert cmds.ls(sl=True) == ["timewarp"]                               # parity 1709
    cmds.DeleteTimeWarp()
    assert cmds.getAttr("time1.enableTimewarp") is False and not cmds.ls(sl=True)    # parity 1710
    cmds.playbackOptions(animationStartTime=1, animationEndTime=48, minTime=10, maxTime=20)
    cmds.PlaybackRangeStartEnd()
    assert cmds.playbackOptions(q=True, minTime=True) == 10                # GUI Maya 2027.3 (parity 1703)
    cmds.expression(s="box.translateY = frame * 0.5;", n="ex")
    cmds.DisableExpressions()
    cmds.currentTime(10)
    assert abs(cmds.getAttr("box.translateY") - 5.0) < 1e-6               # still evaluated (parity 1643)
    cmds.EnableExpressions()
    assert bpy.context.scene.allset_eval.expression


def test_rotation_interpolation_back_to_euler():
    _new()
    c = cmds.polyCube(n="box")[0]
    for t, (x, y) in ((1, (0, 0)), (12, (90, 45)), (24, (30, 120))):
        cmds.setKeyframe(c, attribute="rotateX", t=t, v=x)
        cmds.setKeyframe(c, attribute="rotateY", t=t, v=y)
        cmds.setKeyframe(c, attribute="rotateZ", t=t, v=0)
    plugs = [c + ".rotateX", c + ".rotateY", c + ".rotateZ"]
    cmds.rotationInterpolation(*plugs, convert="quaternion")
    assert _close(cmds.getAttr(c + ".rotate", time=6)[0], (38.8214, 13.6778, -10.7908))     # parity 1676
    cmds.rotationInterpolation(*plugs, convert="euler")
    assert _close(cmds.keyframe(c + ".rotateY", q=True, vc=True), (0, 45, 120), 1e-3)       # parity 1675
