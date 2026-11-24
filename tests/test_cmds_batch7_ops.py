"""maya.cmds look-alike, parity batch 7: time units (currentUnit -time retimes keys / ranges / current time,
playbackOptions), key editing (cutKey -option curve, pasteKey replaceCompletely, breakdowns follow a moved key,
setKeyframe -insert, findKeyframe, mute), sound / audio nodes, lightlink, legacy render layers, Render Setup API,
AbcExport / AbcImport, Rivet / Closest Point / Remove Target. Expected values are Maya 2027's (parity goldens
758-826)."""

import math
import os
import struct
import tempfile
import wave
from importlib import import_module

import bpy

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")
render_setup = import_module(kit.MODULE + ".command_line.render_setup")
menu_map = import_module(kit.MODULE + ".ui.menu_map")


def _new():
    runner.reset()
    cmds.file(new=True, force=True)
    cmds.currentUnit(time="film")


def _close(a, b, tol=1e-3):
    if isinstance(a, (list, tuple)):
        return len(a) == len(b) and all(_close(x, y, tol) for x, y in zip(a, b))
    return abs(a - b) < tol


def _keyed_box():
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (24, 5), (48, 10)):
        cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    return c


def test_time_unit_keeps_keys_in_seconds():
    _new()
    c = _keyed_box()
    film = [cmds.getAttr(c + ".translateX", time=t) for t in (12, 24, 36)]
    cmds.playbackOptions(min=1, max=120, ast=1, aet=200)
    cmds.currentTime(24)
    assert cmds.currentUnit(time="ntsc") == "ntsc"
    assert _close(cmds.keyframe(c, attribute="translateX", q=True, timeChange=True), [1.25, 30, 60])
    assert _close(cmds.currentTime(q=True), 30)
    assert _close([cmds.playbackOptions(q=True, **{k: True}) for k in ("min", "max", "ast", "aet")],
                  [1.25, 150, 1.25, 250])
    assert _close([cmds.getAttr(c + ".translateX", time=t) for t in (15, 30, 45)], film)   # same curve in seconds
    cmds.currentUnit(time="48fps")
    assert cmds.currentUnit(q=True, time=True) == "show"
    assert _close(cmds.keyframe(c, attribute="translateX", q=True, timeChange=True), [2, 48, 96])


def test_time_unit_without_update_keeps_frames():
    _new()
    c = _keyed_box()
    cmds.currentTime(24)
    cmds.currentUnit(time="ntsc", updateAnimation=False)
    assert _close(cmds.keyframe(c, attribute="translateX", q=True, timeChange=True), [1, 24, 48])
    assert _close(cmds.currentTime(q=True), 30)
    assert _close(cmds.getAttr(c + ".translateX", time=30), 6.3557)   # Maya: slopes per second kept


def test_playback_by_and_speeds():
    _new()
    cmds.playbackOptions(by=0.5)
    assert cmds.playbackOptions(q=True, by=True) == 0.5
    cmds.playbackOptions(playbackSpeed=0.5, maxPlaybackSpeed=1)
    assert cmds.playbackOptions(q=True, playbackSpeed=True) == 0.5
    assert cmds.playbackOptions(q=True, maxPlaybackSpeed=True) == 1
    cmds.playbackOptions(fps=25)
    assert cmds.playbackOptions(q=True, fps=True) == 0          # not playing
    assert cmds.currentUnit(q=True, time=True) == "film"


def _five_keys():
    c = cmds.polyCube(n="box")[0]
    for t, v in ((1, 0), (5, 3), (10, 6), (15, 3), (20, 0)):
        cmds.setKeyframe(c, attribute="translateX", t=t, v=v)
    return c


def test_cut_option_curve_keeps_the_shape_at_the_ends():
    _new()
    c = _five_keys()
    before = [cmds.getAttr(c + ".translateX", time=t) for t in (3, 12)]
    cmds.cutKey(c, attribute="translateX", time=(3, 12), option="curve")
    assert _close(cmds.keyframe(c, attribute="translateX", q=True, timeChange=True), [1, 3, 12, 15, 20])
    vals = cmds.keyframe(c, attribute="translateX", q=True, valueChange=True)
    assert _close(vals[1:3], before)
    assert _close(vals[1:3], [1.1667, 5.232])


def test_paste_replace_completely_and_partial_tangents():
    _new()
    a = cmds.polyCube(n="src")[0]
    b = cmds.polyCube(n="dst")[0]
    for t, v in ((1, 0), (5, 4), (10, 2)):
        cmds.setKeyframe(a, attribute="translateY", t=t, v=v)
    for t, v in ((1, 1), (8, 7), (20, 3)):
        cmds.setKeyframe(b, attribute="translateY", t=t, v=v)
    cmds.copyKey(a, attribute="translateY", time=(1, 10))
    cmds.pasteKey(b, attribute="translateY", option="replaceCompletely")
    assert _close(cmds.keyframe(b, attribute="translateY", q=True, timeChange=True), [1, 5, 10])
    assert _close(cmds.keyframe(b, attribute="translateY", q=True, valueChange=True), [0, 4, 2])
    # part of a curve pastes with fixed inner tangents (Maya 796: frame 32 = 4.536)
    _new()
    c = _five_keys()
    cmds.cutKey(c, attribute="translateX", time=(5, 10), option="keys")
    cmds.pasteKey(c, attribute="translateX", time=(30, 30))
    assert _close(cmds.keyframe(c, attribute="translateX", q=True, timeChange=True), [1, 15, 20, 30, 35])
    assert _close(cmds.getAttr(c + ".translateX", time=32), 4.536, 2e-3)


def test_breakdown_follows_a_moved_key():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
    cmds.setKeyframe(c, attribute="translateY", t=21, v=10)
    cmds.setKeyframe(c, attribute="translateY", t=11, v=8, breakdown=True)
    cmds.keyframe(c, attribute="translateY", time=(21, 21), timeChange=41, absolute=True)
    assert cmds.keyframe(c, attribute="translateY", q=True, breakdown=True) == [21.0]


def test_hold_current_keys_keys_animated_channels_only():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
    cmds.setKeyframe(c, attribute="translateX", t=10, v=9)
    cmds.currentTime(5)
    cmds.select(c)
    cmds.setKeyframe(insert=True)
    assert cmds.keyframe(c, q=True, name=True) == ["box_translateX"]
    assert _close(cmds.keyframe(c, attribute="translateX", q=True, timeChange=True), [1, 5, 10])


def test_find_keyframe_does_not_wrap():
    _new()
    c = _five_keys()
    assert cmds.findKeyframe(c, which="next", time=(20, 20)) == 20
    assert cmds.findKeyframe(c, which="previous", time=(1, 1)) == 1
    assert cmds.findKeyframe(c, attribute="translateX", which="next", time=(5, 5)) == 10
    assert cmds.findKeyframe(c, which="first") == 1 and cmds.findKeyframe(c, which="last") == 20


def test_mute_holds_the_value():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
    cmds.setKeyframe(c, attribute="translateX", t=10, v=9)
    cmds.currentTime(4)
    assert cmds.mute(c + ".translateX") == ["mute_box_translateX"]
    assert cmds.mute(c + ".translateX", q=True) is True
    assert cmds.mute(c + ".translateY", q=True) is None
    assert cmds.ls(type="mute") == ["mute_box_translateX"]
    cmds.currentTime(10)
    assert _close(cmds.getAttr(c + ".translateX"), 2.3333)     # held at its frame-4 value (Maya 806)
    cmds.mute(c + ".translateX", disable=True, force=True)
    assert cmds.mute(c + ".translateX", q=True) is False and cmds.ls(type="mute") == []


def _wav(path, seconds):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(8000)
        w.writeframes(b"".join(struct.pack("<h", int(8000 * math.sin(i * 0.1))) for i in range(int(8000 * seconds))))


def test_sound_node():
    _new()
    d = tempfile.mkdtemp()
    p = os.path.join(d, "tone.wav")
    _wav(p, 2.0)
    s = cmds.sound(file=p)
    assert s == "tone" and cmds.nodeType(s) == "audio"
    assert cmds.sound(s, q=True, offset=True) == 0 and cmds.sound(s, q=True, length=True) == 48
    cmds.sound(s, e=True, offset=5, sourceStart=12, sourceEnd=36)
    assert cmds.sound(s, q=True, endTime=True) == 29
    cmds.setAttr(s + ".offset", 20)
    assert cmds.getAttr(s + ".offset") == 20 and cmds.getAttr(s + ".sourceStart") == 12
    b = cmds.sound(file=p, name="second", offset=50)
    assert sorted(cmds.ls(type="audio")) == ["second", "tone"]
    cmds.delete(s)
    assert cmds.ls(type="audio") == [b]


def test_lightlink_make_after_break_relinks():
    _new()
    a = cmds.polyCube(n="boxA")[0]
    cmds.polySphere(n="ballB")
    lt = cmds.listRelatives(cmds.pointLight(n="key"), parent=True)[0]
    lit = lambda: sorted(cmds.lightlink(q=True, light=lt, shapes=False, sets=False) or [])      # noqa: E731
    cmds.lightlink(b=True, light=lt, object=a)
    assert lit() == ["ballB"]
    cmds.lightlink(make=True, light=lt, object=a)
    assert lit() == ["ballB", "boxA"]
    assert menu_map.MAP["Lighting/Shading/Make Light Links"][0] == "allset.light_links"


def test_legacy_render_layers():
    _new()
    a = cmds.polyCube(n="boxA")[0]
    b = cmds.polySphere(n="ballB")[0]
    assert cmds.createRenderLayer(a, name="bg", noRecurse=True) == "bg"
    assert sorted(cmds.ls(type="renderLayer")) == ["bg", "defaultRenderLayer"]
    assert cmds.editRenderLayerMembers("bg", q=True) == ["boxA"]
    cmds.editRenderLayerMembers("bg", b, noRecurse=True)
    cmds.editRenderLayerMembers("bg", a, remove=True)
    assert cmds.editRenderLayerMembers("bg", q=True) == ["ballB"]
    cmds.editRenderLayerGlobals(currentRenderLayer="bg")       # Render Setup mode: stays on the default layer
    assert cmds.editRenderLayerGlobals(q=True, currentRenderLayer=True) == "defaultRenderLayer"
    assert cmds.nodeType("bg") == "renderLayer"


def test_render_setup_override():
    _new()
    a = cmds.polyCube(n="boxA")[0]
    b = cmds.polySphere(n="ballB")[0]
    rs = render_setup.instance()
    lay = rs.createRenderLayer("beauty")
    col = lay.createCollection("balls")
    col.getSelector().setPattern("ball*")
    ov = col.createAbsoluteOverride(b + "Shape", "visibility")
    ov.setAttrValue(0)
    rs.switchToLayer(lay)
    assert sorted(col.getSelector().names()) == ["|ballB"]
    assert not cmds.getAttr(b + "Shape.visibility") and cmds.getAttr(a + "Shape.visibility")
    rs.switchToLayer(rs.getDefaultRenderLayer())
    assert cmds.getAttr(b + "Shape.visibility")
    assert "from" in runner.prepare("import maya.app.renderSetup.model.renderSetup as renderSetup\n")


def test_alembic_round_trip_roots_and_namespaces():
    _new()
    d = tempfile.mkdtemp()
    assert cmds.loadPlugin("AbcExport", quiet=True) == ["AbcExport"]
    c = cmds.polyCube(n="box")[0]
    cmds.move(0, 2, 0, c)
    g = cmds.group(c, n="grp")
    cmds.move(5, 0, 0, g)
    path = os.path.join(d, "local.abc")
    cmds.AbcExport(j="-frameRange 1 1 -root |grp|box -file " + path)
    cmds.delete(g)
    cmds.AbcImport(path, mode="import")
    assert cmds.listRelatives("box", parent=True) is None                  # only the root, local transform
    assert _close(cmds.xform("box", q=True, ws=True, t=True), [0, 2, 0])
    assert cmds.ls(sl=True) == []
    _new()
    cmds.namespace(add="chr")
    c = cmds.polyCube(n="chr:box")[0]
    path = os.path.join(d, "ns.abc")
    cmds.AbcExport(j="-frameRange 1 1 -root |chr:box -file " + path)
    cmds.delete(c)
    cmds.AbcImport(path, mode="import")
    assert bpy.data.objects.get("chr:box") is not None


def test_rivet_and_closest_point():
    _new()
    p = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n="plate")[0]
    cmds.select(p + ".vtx[4]")
    assert bpy.ops.allset.rivet() == {'FINISHED'}
    loc = bpy.data.objects["pinOutput"]
    assert loc.parent is None and cmds.getAttr("pinOutput.translateX") == 0
    assert cmds.ls(sl=True) == ["uvPin1", "pinOutput"]       # Maya 2027 lists the pin node first (selection order)
    assert menu_map.MAP["Constrain/Rivet"] == "allset.rivet"
    _new()
    s = cmds.polySphere(r=1, n="ball")[0]
    loc = cmds.spaceLocator(n="probe")[0]
    cmds.select(s, loc)
    assert bpy.ops.allset.closest_point() == {'FINISHED'}
    cmds.move(3, 0, 0, "cpConstraintIn")
    assert _close(cmds.xform("cpConstraintPos", q=True, ws=True, t=True), [1, 0, 0], 2e-2)
    assert cmds.xform(loc, q=True, ws=True, t=True) == [0, 0, 0]


def test_remove_last_target_deletes_the_constraint_node():
    _new()
    a = cmds.spaceLocator(n="tgtA")[0]
    t = cmds.polyCube(n="box")[0]
    oc = cmds.orientConstraint(a, t)[0]
    cmds.select(a, t)
    assert bpy.ops.allset.remove_constraint_target() == {'FINISHED'}
    assert not cmds.objExists(oc)
