"""Maya's Trax clip evaluation (operators/trax_eval.py, command_line/cmds_trax_ops.py): relative / absolute clip
offsets, chains, weights, hold, cycles, scale, disabled clips and blends, the generated result track, the
clipSchedule weight / hold / cycle flags and Set Clip Ghost Root. Values from Maya 2027.3 (parity 2923-2928,
2909, 2915)."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
te = import_module(kit.MODULE + ".operators.trax_eval")
tc = import_module(kit.MODULE + ".operators.trax_clips")

UP_AXIS = 'Y'
T = (-5, 1, 5, 10, 12, 16, 20, 24, 25, 29, 30, 34, 36, 40, 44, 45, 50, 53, 60, 70, 80)


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _two_clips():
    """clipA (1-24: tx 3 -> 10, ry 10 -> 50) scheduled, clipB (tx 20 -> 25, ry 100 -> 110) in the library."""
    c = cmds.polyCube(n="box")[0]
    for a, kv in {"translateX": ((1, 3), (24, 10)), "rotateY": ((1, 10), (24, 50))}.items():
        for t, v in kv:
            cmds.setKeyframe(c, attribute=a, t=t, v=v)
    ch = cmds.character(c + ".translateX", c + ".rotateY", n="char1")
    cmds.clip(ch, startTime=1, endTime=24, name="clipA", scheduleClip=True)
    for a, kv in {"translateX": ((1, 20), (11, 25)), "rotateY": ((1, 100), (11, 110))}.items():
        for t, v in kv:
            cmds.setKeyframe(c, attribute=a, t=t, v=v)
    cmds.clip(ch, startTime=1, endTime=11, name="clipB", scheduleClip=False)
    return c, ch, cmds.character(ch, q=True, scheduler=True)


def _at(c, attr, times=T):
    return [round(cmds.getAttr(f"{c}.{attr}", time=t), 4) for t in times]


def test_relative_translate_absolute_rotate():
    _new()
    c, _ch, sched = _two_clips()
    cmds.clipSchedule(sched, instance="clipBSource", start=30, track=1)
    assert sorted(tc.instance_names(bpy.context.scene)) == ["clipA", "clipB"], "named after the source, like Maya"
    # Maya 2027.3 (parity 2923): translate continues from clipA's end, rotation is clipB's own value
    assert _at(c, "translateX") == [3.0, 3.0, 3.5615, 5.3767, 6.2719, 8.0485, 9.4385, 10.0, 10.0, 10.0, 10.0,
                                    11.76, 13.24, 15.0, 15.0, 15.0, 15.0, 15.0, 15.0, 15.0, 15.0]
    assert _at(c, "rotateY") == [10.0, 10.0, 13.2087, 23.581, 28.6965, 38.8485, 46.7913, 50.0, 50.0, 50.0, 100.0,
                                 103.52, 106.48, 110.0, 110.0, 110.0, 110.0, 110.0, 110.0, 110.0, 110.0]


def test_overlap_adds():
    _new()
    c, _ch, sched = _two_clips()
    cmds.clipSchedule(sched, instance="clipBSource", start=10, track=1)
    # parity 2924: the overlapping clip adds its change (relative) or its whole value (absolute) while both play
    assert _at(c, "translateX", (12, 24, 40)) == [6.7919, 15.0, 15.0]
    assert _at(c, "rotateY", (10, 12, 24, 40)) == [123.581, 129.7365, 50.0, 50.0]


def test_hold_cycles_scale_and_query():
    _new()
    c, _ch, sched = _two_clips()
    cmds.clipSchedule(sched, instance="clipBSource", start=30, track=1)
    cmds.clipSchedule(sched, clipIndex=0, hold=20)
    cmds.clipSchedule(sched, clipIndex=1, preCycle=1)
    cmds.clipSchedule(sched, clipIndex=1, postCycle=2)
    cmds.clipSchedule(sched, clipIndex=1, scale=0.5)
    assert cmds.clipSchedule(sched, q=True, clipIndex=0, hold=True) == 20.0
    assert cmds.clipSchedule(sched, q=True, clipIndex=1, preCycle=True) == 1.0
    assert cmds.clipSchedule(sched, q=True, clipIndex=1, postCycle=True) == 2.0
    assert sorted(cmds.clipSchedule(sched, q=True)) == [
        "clipA,0,1.000000,1.000000,24.000000,1.000000,0.000000,0.000000,20.000000\n",
        "clipB,1,30.000000,1.000000,11.000000,0.500000,1.000000,2.000000,0.000000\n"]
    # parity 2926
    assert _at(c, "translateX", (25, 29, 30, 34, 36, 40, 44, 45)) == [5.0, 9.48, 10.0, 14.48, 15.52, 20.0, 24.48,
                                                                     25.0]
    assert _at(c, "rotateY", (25, 29, 30, 36, 44, 45)) == [150.0, 158.96, 150.0, 151.04, 158.96, 110.0]


def test_weights_disabled_and_blend():
    _new()
    c, _ch, sched = _two_clips()
    cmds.clipSchedule(sched, instance="clipBSource", start=30, track=1)
    cmds.clipSchedule(sched, clipIndex=0, weight=0.5)
    assert cmds.clipSchedule(sched, q=True, clipIndex=0, weight=True) == 0.5
    # weight scales the clip's change from its start; the first clip's start value stays
    assert _at(c, "translateX", (1, 24, 40)) == [3.0, 6.5, 11.5]
    assert _at(c, "rotateY", (24, 40)) == [30.0, 110.0]
    cmds.clipSchedule(sched, clipIndex=0, enable=False)
    assert _at(c, "translateX", (1, 40)) == [20.0, 25.0], "a disabled clip is left out (clipB holds back)"
    _new()
    c, _ch, sched = _two_clips()
    cmds.clipSchedule(sched, instance="clipBSource", start=10, track=1)
    cmds.clipSchedule(sched, blend=(0, 1))
    # parity 2928: (1 - b) * clipA + b * (clipA + clipB's change) / clipB's absolute rotation
    assert _at(c, "translateX", (12, 16, 20)) == [6.3759, 9.9925, 14.4385]
    assert _at(c, "rotateY", (12, 16, 20)) == [43.1652, 79.4274, 110.0]


def test_result_track_and_sub_frames():
    _new()
    c, _ch, sched = _two_clips()
    cmds.clipSchedule(sched, instance="clipBSource", start=30, track=1)
    ob = bpy.data.objects[c]
    names = [tr.name for tr in ob.animation_data.nla_tracks]
    clips = [tr.name for tr in tc.clip_tracks(ob)]
    assert names.index(te.TRACK_NAME) == names.index(clips[-1]) + 1, "right above the clip tracks"
    res = [tr for tr in ob.animation_data.nla_tracks if tr.name == te.TRACK_NAME][0]
    assert res.strips[0].action.name.startswith(".TraxResult.") and res.strips[0].blend_type == 'REPLACE'
    # between frames the result follows the clips (not a straight line between whole frames)
    for t in (5.5, 12.25, 33.5):
        sc = bpy.context.scene
        sc.frame_set(int(t), subframe=t - int(t))
        want = te.evaluate(ob, "location", 0, t)
        assert abs(ob.location.x - want) < 1e-4, (t, ob.location.x, want)
    # moving a strip in the NLA editor rebuilds the result before the next frame
    st = tc.instances(bpy.context.scene, "clipB")[0][2]
    st.frame_start_ui = 40
    assert round(cmds.getAttr(c + ".translateX", time=46), 4) == 13.24
    # deleting every clip drops the result track
    tc.delete_source(bpy.context.scene, bpy.data.actions["clipBSource"])
    tc.delete_source(bpy.context.scene, bpy.data.actions["clipASource"])
    bpy.context.scene.frame_set(1)
    assert te.TRACK_NAME not in [tr.name for tr in ob.animation_data.nla_tracks]
    assert not [a for a in bpy.data.actions if a.get(te.RESULT)]


def test_set_clip_ghost_root():
    _new()
    c, ch, _sched = _two_clips()
    import_module(kit.MODULE + ".command_line.cmds_cov18_ops").setCurrentCharacters('{"char1"}')
    cmds.select(c)
    cmds.performSetOffsetObject()
    cmds.performSetHierarchyRoot()
    assert cmds.ls(type="clipToGhostData") == ["clipToGhostData1"]
    assert cmds.nodeType("clipToGhostData1") == "clipToGhostData" and cmds.objExists("clipToGhostData1")
    # parity 2915
    assert sorted(cmds.listConnections("clipToGhostData1", connections=True, plugs=True)) == [
        "char1.message", "clipA.postCycle", "clipA.preCycle", "clipA.sourceEnd", "clipA.sourceStart",
        "clipToGhostData1.character", "clipToGhostData1.clipPostCycle[0]", "clipToGhostData1.clipPreCycle[0]",
        "clipToGhostData1.clipSourceEnd[0]", "clipToGhostData1.clipSourceStart[0]"]
    assert cmds.ls(sl=True) == [c]
