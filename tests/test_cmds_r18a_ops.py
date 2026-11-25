"""Parity round 18a: Shape Editor > Edit > Group (blendShape target directories), Buffer Curve > Reference, Trax
Copy Channel Offsets / Group / Ungroup. Values from GUI Maya 2027.3."""

from importlib import import_module

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _td(bs):
    return [(i, cmds.getAttr(bs + ".targetDirectory[%d].directoryName" % i),
             list(cmds.getAttr(bs + ".targetDirectory[%d].childIndices" % i)),
             cmds.getAttr(bs + ".targetDirectory[%d].parentIndex" % i))
            for i in cmds.getAttr(bs + ".targetDirectory", multiIndices=True) or []]


def _pd(bs):
    return [cmds.getAttr(bs + ".parentDirectory[%d]" % i)
            for i in cmds.getAttr(bs + ".parentDirectory", multiIndices=True) or []]


def test_shape_editor_new_group():
    _new()
    b = cmds.polyCube(n="base")[0]
    t1 = cmds.polyCube(n="tgt")[0]
    t2 = cmds.polyCube(n="tgt2")[0]
    bs = cmds.blendShape(t1, t2, b, n="bs1")[0]
    assert _td(bs) == [(0, "Group", [0, 1], 0)] and _pd(bs) == [0, 0]
    cmds.select(bs)
    assert cmds.ls(sl=True) == ["bs1"]
    assert cmds.ShapeEditorNewGroup() == "Group 1"                                                 # row 2855
    assert _td(bs) == [(0, "Group", [0, -1], 0), (1, "Group 1", [1], 0)]
    assert _pd(bs) == [0, 1]
    assert cmds.ls(sl=True) == ["bs1"]
    assert cmds.blendShapeCreateGroupForSelected() == "Group 2"          # the newest target again: into Group 2
    assert _td(bs) == [(0, "Group", [0, -1], 0), (1, "Group 1", [-2], 0), (2, "Group 2", [1], 1)]


def test_reference_buffer_curve_keeps_snapshot():
    _new()
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (10, 4), (20, 9)):
        cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    cmds.selectKey(c, attribute="translateX", t=(1, 20))
    cmds.bufferCurve(animation="keys", overwrite=True)
    cmds.keyframe(c, attribute="translateX", t=(20, 20), absolute=True, valueChange=12)
    assert cmds.makeReferenceBufferCurve("graphEditor1GraphEd") == 0       # not from a reference: buffer kept
    cmds.bufferCurve(animation="keys", swap=True)                                                  # row 2907
    assert [round(v, 4) for v in cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)] == [0, 4, 9]


def _trax():
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (12, 6), (24, 10)):
        cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    ch = cmds.character(c + ".translateX", n="char1")
    cmds.clip(ch, startTime=1, endTime=24, name="clip1", scheduleClip=True)
    sched = cmds.character(ch, q=True, scheduler=True)
    cmds.clipSchedule(sched, instance="clip1Source", start=30, track=1)
    return c, ch, sched


def test_trax_copy_offsets_group_ungroup():
    _new()
    _c, _ch, sched = _trax()
    before = sorted(cmds.clipSchedule(sched, q=True))
    cmds.select("clip1")
    try:
        cmds.copyClipChannelOffsets()
        raise AssertionError("expected an error")
    except RuntimeError:
        pass
    cmds.select("clip1", "clip2")
    cmds.copyClipChannelOffsets()                                                                 # row 2912
    assert cmds.createCharacterSummary("{}") == "group1"                                          # row 2913
    assert sorted(cmds.ls(type="character")) == ["char1"]
    assert sorted(cmds.clipSchedule(sched, q=True)) == before
    assert cmds.ls(sl=True) == ["clip1", "clip2"]
    assert cmds.removeFromCharacterSummary("{}") == ["group1"]                                    # row 2914
    try:
        cmds.removeFromCharacterSummary("{}")
        raise AssertionError("expected an error")
    except RuntimeError:
        pass
    assert sorted(cmds.clipSchedule(sched, q=True)) == before
