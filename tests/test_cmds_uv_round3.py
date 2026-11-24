"""maya.cmds look-alike, UV round 3 (command_line/cmds_uv_ops.py, operators/uv_modify.py): Maya UV ids (a primitive's
by vertex id, a projection's by face corner), polyEditUV on a face's UVs, polyFlipUV, polyEvaluate
-boundingBoxComponent2d, polyStraightenUVBorder, polyPinUV, legacy unfold, Set Texel Density's pivot (values from Maya
2027, parity rows 330-342)."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
rmb_nodes = import_module(kit.MODULE + ".marking.rmb_nodes")

UP_AXIS = 'Y'          # Maya scenes: planar projection along Y = down the bumped plane's normal


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _inputs(name):
    return [n[0] for n in rmb_nodes.input_nodes(bpy.data.objects[name])]


def _face_uvs(name, fi):
    me = bpy.data.objects[name].data
    layer = me.uv_layers.active
    return [tuple(round(c, 4) for c in layer.data[li].uv) for li in me.polygons[fi].loop_indices]


def _uv_of_vertex(name, v):
    me = bpy.data.objects[name].data
    layer = me.uv_layers.active
    return {tuple(round(c, 4) for c in layer.data[l.index].uv) for l in me.loops if l.vertex_index == v}


def test_uv_ids_primitive_and_projection():
    _new()
    cube = cmds.polyCube()[0]
    assert cmds.ls(cmds.polyListComponentConversion(cube + ".f[1]", ff=True, tuv=True), fl=True) == \
        [cube + ".map[%d]" % i for i in (2, 3, 4, 5)]
    plane = cmds.polyPlane(sx=2, sy=2)[0]
    before = _uv_of_vertex(plane, 4)
    cmds.polyEditUV(plane + ".map[4]", u=0.2, v=0.1)        # a fresh plane: map id = vertex id
    after = _uv_of_vertex(plane, 4)
    assert len(after) == 1 and before != after
    # a projection numbers its UVs by face corner: map[4] = the second corner of face 1 (vertex 2 here)
    pl = cmds.polyPlane(w=2, h=2, sx=4, sy=4)[0]
    cmds.polyPlanarProjection(pl + ".f[*]", mapDirection="y")
    u, v = cmds.polyEditUV(pl + ".map[4]", q=True)
    assert _uv_of_vertex(pl, 2) == {(round(u, 4), round(v, 4))}, (u, v, _uv_of_vertex(pl, 2))


def test_edit_flip_and_bounding_box():
    _new()
    cube = cmds.polyCube()[0]
    uvs = cmds.polyListComponentConversion(cube + ".f[1]", toUV=True)
    (u0, u1), (v0, v1) = cmds.polyEvaluate(uvs, boundingBoxComponent2d=True)
    assert (round(u0, 4), round(u1, 4), round(v0, 4), round(v1, 4)) == (0.33, 0.6633, 0.25, 0.5)
    cmds.polyEditUV(uvs, u=0.1, v=0.2)
    assert _face_uvs(cube, 1) == [(0.43, 0.45), (0.7633, 0.45), (0.7633, 0.7), (0.43, 0.7)]
    assert _inputs(cube)[0] == "polyTweakUV1"
    cube = cmds.polyCube()[0]
    assert cmds.polyFlipUV(cube + ".f[1]", flipType=0, local=True) == ["polyFlipUV1"]
    assert _face_uvs(cube, 1) == [(0.6633, 0.25), (0.33, 0.25), (0.33, 0.5), (0.6633, 0.5)]
    assert _face_uvs(cube, 0)[2:] == [(0.6633, 0.25), (0.33, 0.25)], "the neighbour keeps its UVs"
    cube = cmds.polyCube()[0]
    cmds.polyFlipUV(cube + ".f[*]", flipType=1, local=False)
    assert _face_uvs(cube, 0) == [(0.33, 0.0), (0.6633, 0.0), (0.6633, -0.25), (0.33, -0.25)]


def test_straighten_pin_and_legacy_unfold():
    _new()
    pl = cmds.polyPlane(sx=4, sy=4)[0]
    cmds.polyEditUV(pl + ".map[1]", u=0.03, v=0.0)
    assert cmds.polyStraightenUVBorder(pl + ".map[*]", curvature=0, preserveLength=1, blendOriginal=0) == \
        ["polyStraightenUVBorder1"]
    assert _uv_of_vertex(pl, 1) == {(0.28, 0.0)}, "a run closing the whole border stays, like Maya"
    pl = cmds.polyPlane(w=2, h=2, sx=4, sy=4)[0]
    cmds.move(0, 0.6, 0, pl + ".vtx[12]", relative=True)
    cmds.polyPlanarProjection(pl + ".f[*]", mapDirection="y")
    cmds.polyPinUV(pl + ".map[0]", value=1)
    uv_ops = import_module(kit.MODULE + ".command_line.cmds_uv_ops")
    me = bpy.data.objects[pl].data
    assert len(uv_ops.pinned(me)) == 1, "one corner: vertex 0's"
    cmds.polyPinUV(pl, operation=1)
    assert not uv_ops.pinned(me)
    cmds.unfold(pl + ".map[*]", pinSelected=False, pinUvBorder=True)
    (u,) = {p[0] for p in _uv_of_vertex(pl, 7)}
    (v,) = {p[1] for p in _uv_of_vertex(pl, 7)}
    assert u == 0.5 and abs(v - 0.266) < 2e-3, (u, v)      # Maya 2027: (0.5, 0.26596)
    assert _uv_of_vertex(pl, 2) == {(0.5, 0.0)}, "border pinned"
