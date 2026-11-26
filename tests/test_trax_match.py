"""Trax Match Clips (operators/trax_match.py, command_line/cmds_gaps_trax_ops.py): clipMatching's offsetXform (Full /
Projected translation and rotation, the clip percentages), the clip result with the offset, ``getAttr
<clip>.offsetXform``, the current time Maya leaves and the Match Clips menu procedure. Values from Maya 2027.3
(parity 2931-2935)."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
mel_ops = import_module(kit.MODULE + ".command_line.cmds_uifix_ops")
tm = import_module(kit.MODULE + ".operators.trax_match")
cov18 = import_module(kit.MODULE + ".command_line.cmds_cov18_ops")

UP_AXIS = 'Y'
T = (1, 12, 24, 27, 30, 35, 40, 47, 53, 58)


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _build(rx=0, rz=0):
    cmds.playbackOptions(min=1, max=60, ast=1, aet=60)
    c = cmds.polyCube(n="box")[0]
    for a, v0, v1 in (("translateX", 0, 10), ("translateY", 1, 2), ("translateZ", 0, 5), ("rotateX", 0, rx),
                      ("rotateY", 0, 90), ("rotateZ", 0, rz)):
        cmds.setKeyframe(c, attribute=a, t=1, v=v0)
        cmds.setKeyframe(c, attribute=a, t=24, v=v1)
    ch = cmds.character(c, n="char1")
    cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
    sched = cmds.character(ch, q=True, scheduler=True)
    cmds.clipSchedule(sched, instance="clip1Source", start=30, track=1)
    cov18.setCurrentCharacters('{"char1"}')
    cmds.select(c)
    cmds.performSetOffsetObject()
    return c, ch


def _at(c, attr):
    return [round(cmds.getAttr(f"{c}.{attr}", time=t), 4) for t in T]


def _close(a, b, tol=2e-4):
    a = list(a)
    return len(a) == len(b) and all(abs(x - y) <= tol for x, y in zip(a, b))


def test_full_match_yaw_clip():
    _new()
    c, ch = _build()
    cmds.select(ch, c)
    assert bpy.context.scene.get("allset_selected_characters") == ["char1"]
    cmds.clipMatching(mt=1, mr=1, cs=("clip2", 0.0), cd=("clip1", 1.0))
    # parity 2931: Maya's offsetXform and the clip result (translation added, yaw added)
    got = cmds.getAttr("clip2.offsetXform")
    assert _close(got, [0, 0, -1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 10, 1, 5, 1], 1e-5), got
    assert cmds.getAttr("clip1.offsetXform") == list(tm.IDENTITY)
    assert _close(_at(c, "tx"), [0.0, 4.6741, 10.0, 10.0, 10.0, 11.2123, 14.0273, 18.3135, 20.0, 20.0])
    assert _close(_at(c, "ry"), [0.0, 42.0671, 90.0, 90.0, 90.0, 100.9107, 126.2456, 164.8212, 180.0, 180.0])
    assert abs(cmds.currentTime(q=True) - 24.0) < 1e-6, "Maya ends at the destination's match time"


def test_projected_match_tilted_clip():
    _new()
    c, ch = _build(rx=30, rz=20)
    cmds.select(ch, c)
    cmds.clipMatching(mt=2, mr=2, cs=("clip2", 0.2), cd=("clip1", 0.9))
    # parity 2932: yaw = the twist of each pose about Y; translation without Y
    assert _close(cmds.getAttr("clip2.offsetXform"),  # noqa
                  [0.2031, 0, -0.9791, 0, 0, 1, 0, 0, 0.9791, 0, 0.2031, 0, 8.9996, 0, 5.7727, 1])
    assert _close(_at(c, "ty"), [1.0, 1.4674, 2.0, 2.0, 1.0, 1.1212, 1.4027, 1.8313, 2.0, 2.0])
    assert _close(_at(c, "rz"), [0.0, 9.3482, 20.0, 20.0, 0.0, 11.7738, 34.8612, 55.7737, 60.8324, 60.8324])
    assert abs(cmds.currentTime(q=True) - 21.7) < 1e-4


def test_offset_math():
    # pure functions (Maya row-vector convention)
    xf = tm.offset((tm.Vector((0, 1, 0)), (0, 0, 0)), (tm.Vector((10, 2, 5)), (0, 90, 0)), 1, 1)
    assert _close(xf, [0, 0, -1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 10, 1, 5, 1], 1e-5)
    assert tm.offset((tm.Vector((1, 2, 3)), (0, 0, 0)), (tm.Vector((4, 5, 6)), (0, 0, 0)), 2, 0)[12:15] == [3.0, 0.0, 3.0]
    t, r = tm.apply((1, 2, 3), (0, 10, 0), xf)
    assert _close(list(t), [11, 3, 8], 1e-5) and _close(list(r), [0, 100, 0], 1e-4)
    assert tm.apply((1, 2, 3), (5, 6, 7), None) == (tm.Vector((1, 2, 3)), (5, 6, 7))


def test_match_clips_menu_checks_and_match():
    _new()
    c, ch = _build()
    try:
        mel_ops.match_clips()
        raise AssertionError("no match node: Maya refuses")
    except RuntimeError as e:
        assert str(e) == "No match node specified for char1"
    for st in (s for ob in bpy.context.scene.objects if ob.animation_data for tr in ob.animation_data.nla_tracks
               for s in tr.strips):
        st.select = st.name in ("clip1", "clip2")
    mel_ops.match_clips({"match_node": "box"})
    assert _close(cmds.getAttr("clip2.offsetXform"), [0, 0, -1, 0, 0, 1, 0, 0, 1, 0, 0, 0, 10, 1, 5, 1], 1e-5)


def test_no_offset_object():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
    cmds.setKeyframe(c, attribute="translateX", t=10, v=5)
    ch = cmds.character(c, n="char1")
    cmds.clip(ch, startTime=1, endTime=10, name="clip1", scheduleClip=True)
    sched = cmds.character(ch, q=True, scheduler=True)
    cmds.clipSchedule(sched, instance="clip1Source", start=20, track=1)
    cmds.select(ch, c)
    try:
        cmds.clipMatching(mt=1, cs=("clip2", 0.0), cd=("clip1", 1.0))
        raise AssertionError("needs a clip ghost root")
    except RuntimeError as e:
        assert "No offset object" in str(e)
