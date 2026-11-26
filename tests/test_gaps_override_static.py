"""Override animation layers hold a static value for member attributes they have no curve for (Maya: the
animBlendNode's inputB = the attribute's value at the current time when the object joins the layer; parity 3628,
measured in mayapy: added at frame 1 the layer holds tx = 1 on every frame, added at frame 10 it holds tx(10), weight
0.5 blends it with BaseAnimation). The static value is not a layer curve (findCurveForPlug: none) and a key on that
attribute replaces it with a real curve. Also: Maya's polyExtrudeFacet side walls take the extruded face's UVs
(parity 3550) and polyBevel3 numbers both long edges of a bevelled edge's strip together (parity 3409)."""

from importlib import import_module

import bpy

import kit

UP_AXIS = 'Y'

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _layered(cur):
    _new()
    cmds.playbackOptions(min=1, max=20, ast=1, aet=20)
    c = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(c, attribute="translateX", t=1, v=1)
    cmds.setKeyframe(c, attribute="translateX", t=20, v=3)
    cmds.setKeyframe(c, attribute="translateY", t=1, v=0)
    cmds.setKeyframe(c, attribute="translateY", t=20, v=5)
    cmds.currentTime(cur)
    cmds.select(c)
    lay = cmds.animLayer("layerA", addSelectedObjects=True, override=True)
    cmds.setKeyframe(c, attribute="translateY", t=5, v=3, animLayer=lay)
    return c, lay


def _tx(frames):
    return [round(cmds.getAttr("box.tx", t=f), 4) for f in frames]


def test_override_layer_holds_value_at_add_time():
    _layered(1)
    assert _tx((1, 5, 10, 20)) == [1.0, 1.0, 1.0, 1.0]
    assert cmds.animLayer("layerA", q=True, findCurveForPlug="box.tx") is None
    assert cmds.animLayer("layerA", q=True, findCurveForPlug="box.ty")


def test_override_static_at_other_frame_and_weight():
    _layered(10)
    assert _tx((1, 20)) == [1.9211, 1.9211]
    cmds.animLayer("layerA", e=True, weight=0.5)
    assert _tx((1, 5, 10, 20)) == [1.4606, 1.5749, 1.9211, 2.4606]


def test_key_replaces_static_value():
    c, lay = _layered(1)
    cmds.setKeyframe(c, attribute="translateX", t=8, v=5, animLayer=lay)
    assert cmds.keyframe(cmds.animLayer(lay, q=True, findCurveForPlug="box.tx")[0], q=True, tc=True) == [8.0]
    assert _tx((1, 20)) == [5.0, 5.0]


def test_additive_layer_has_no_static_value():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.setKeyframe(c, attribute="translateX", t=1, v=1)
    cmds.setKeyframe(c, attribute="translateX", t=20, v=3)
    cmds.select(c)
    cmds.animLayer("layerA", addSelectedObjects=True)
    assert _tx((1, 20)) == [1.0, 3.0]


def _face_uvs(name, f):
    me = bpy.data.objects[name].data
    uv = me.uv_layers.active.data
    poly = me.polygons[f]
    return [tuple(round(c, 4) for c in uv[i].uv) for i in poly.loop_indices]


def test_extrude_walls_take_the_faces_uvs():
    _new()
    c = cmds.polyCube(n="ext")[0]
    cmds.polyExtrudeFacet(c + ".f[1]", ltz=1)
    assert _face_uvs("ext", 7) == [(0.6633, 0.25), (0.6633, 0.5), (0.6633, 0.5), (0.6633, 0.25)]
    assert _face_uvs("ext", 9) == [(0.33, 0.5), (0.33, 0.25), (0.33, 0.25), (0.33, 0.5)]


def test_bevel_strip_long_edges_numbered_together():
    _new()
    c = cmds.polyCube(n="chamfer")[0]
    cmds.polyBevel3(c + ".e[0:3]", f=0.25, sg=1, oaf=1)
    me = bpy.data.objects["chamfer"].data
    got = [sorted(me.edges[i].vertices) for i in range(16, 24)]
    assert got == [[1, 3], [0, 2], [4, 6], [5, 7], [8, 10], [9, 11], [12, 14], [13, 15]], got
