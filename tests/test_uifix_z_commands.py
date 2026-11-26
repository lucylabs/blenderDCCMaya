"""uifix lane: commands the parity UI layer found missing (command_line/cmds_uifix_ops.py, operators/uifix_z_ops.py):
Set Range to Sound Length reads the Time Slider's displayed sound, Hypershade Export Selected Network, Modify > Asset >
Publish Node, Trax Match Clips' checks."""

import os
import struct
import tempfile
import wave
from importlib import import_module

import bpy

import kit

menu_map = import_module(kit.MODULE + ".ui.menu_map")


def _shim():
    import_module(kit.MODULE + ".command_line.cmds_shim")
    return import_module(kit.MODULE + ".command_line.cmds_shim"), import_module(kit.MODULE + ".command_line.cmds_uifix_ops")


def _clear():
    if bpy.context.mode != 'OBJECT':
        bpy.ops.object.mode_set(mode='OBJECT')
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)


def _wav(seconds=2):
    path = os.path.join(tempfile.mkdtemp(), "tone.wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(8000)
        w.writeframes(struct.pack("<h", 0) * 8000 * seconds)
    return path


def test_items_are_mapped():
    assert menu_map.spec("Hypershade/File/Export Selected Network")[1] == "allset.hs_export_network"
    assert menu_map.spec("Modify/Asset/Publish Node")[1] == "allset.publish_node"
    assert hasattr(bpy.types, "ALLSET_MT_time_slider_audio")


def test_sound_length_uses_the_displayed_sound_only():
    cmds, ops = _shim()
    scene = bpy.context.scene
    if scene.sequence_editor:
        scene.sequence_editor_clear()
    scene.render.fps, scene.render.fps_base = 24, 1.0
    node = cmds.sound(file=_wav(), offset=1, n="tone")
    cmds.playbackOptions(min=1, max=120)
    cmds.PlaybackRangeSound()                    # Maya: cmds.sound doesn't display it -> range unchanged
    assert (cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True)) == (1, 120)
    assert cmds.timeControl("timeControl1", q=True, sound=True) == ""
    cmds.timeControl("timeControl1", e=True, sound=node, displaySound=True)
    assert cmds.timeControl("timeControl1", q=True, sound=True) == node
    cmds.PlaybackRangeSound()
    assert (cmds.playbackOptions(q=True, min=True), cmds.playbackOptions(q=True, max=True)) == (1, 49)
    cmds.timeControl("timeControl1", e=True, displaySound=False)
    assert ops.displayed_sound(scene) is None
    # Time Slider > Audio: picking the sound shows it, picking it again hides it
    assert bpy.ops.allset.ts_display_sound(sound=node) == {'FINISHED'}
    assert ops.displayed_sound(scene).name == node
    bpy.ops.allset.ts_display_sound(sound=node)
    assert ops.displayed_sound(scene) is None
    scene.sequence_editor_clear()


def test_export_selected_network_writes_the_material():
    cmds, ops = _shim()
    _clear()
    mat = cmds.shadingNode("lambert", asShader=True, n="netMat")
    cmds.select(mat)
    cmds.HypershadeExportSelectedNetwork()         # a script: Maya's file dialog isn't answered, nothing changes
    assert mat in cmds.ls(materials=True)
    path = os.path.join(tempfile.mkdtemp(), "net.ma")
    assert bpy.ops.allset.hs_export_network('EXEC_DEFAULT', filepath=path) == {'FINISHED'}
    text = open(path).read()
    assert text.startswith("//Maya ASCII") and 'createNode lambert -n "netMat";' in text
    assert "lambert1" not in text          # only the selected network


def test_publish_node_binds_the_selected_member():
    cmds, _ops = _shim()
    _clear()
    a = cmds.polyCube(n="pubBox")[0]
    b = cmds.polySphere(n="pubBall")[0]
    ct = cmds.container(n="pubAsset", addNode=[a, b])
    cmds.select(a)
    cmds.PublishNode()
    assert cmds.containerPublish(ct, q=True, publishNode=True) == ["name"]
    assert cmds.containerPublish(ct, q=True, bindNode=True) == ["name", a]
    cmds.select(b)
    assert bpy.ops.allset.publish_node('EXEC_DEFAULT', publish_name="ballPub") == {'FINISHED'}
    assert cmds.containerPublish(ct, q=True, bindNode=True) == ["name", a, "ballPub", b]
    cmds.select(clear=True)
    try:
        cmds.PublishNode()
    except RuntimeError:
        pass
    else:
        raise AssertionError("Publish Node without an asset member selected must fail")


def test_match_clips_checks_like_maya():
    cmds, ops = _shim()
    _clear()
    c = cmds.polyCube(n="mbox")[0]
    cmds.setKeyframe(c, attribute="translateX", t=1, v=0)
    cmds.setKeyframe(c, attribute="translateX", t=24, v=10)
    ch = cmds.character(c + ".translateX", n="mchar")
    bpy.context.scene.keying_sets.active_index = [k.bl_label for k in bpy.context.scene.keying_sets].index(ch)
    for opts, msg in (({}, ops.MSG_NO_MATCH.format(ch)), ({"match_node": ch}, ops.MSG_BAD_MATCH),
                      ({"match_node": c}, ops.MSG_NO_OFFSET)):
        try:
            ops.match_clips(opts)
        except RuntimeError as ex:
            assert str(ex) == msg, (str(ex), msg)
        else:
            raise AssertionError(msg)
    try:
        cmds.performMatchClip("0")
    except RuntimeError as ex:
        assert str(ex).endswith(ops.MSG_NO_MATCH.format(ch))
    else:
        raise AssertionError("performMatchClip 0 must fail without a match node")
