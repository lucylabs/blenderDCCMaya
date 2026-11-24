"""maya.cmds look-alike, UV follow-up (command_line/cmds_uv_ops2.py, cmds_uv_ops.py, cmds_curve_ops3.py): polyMapDel
(faces without UVs), polyMergeUV / polyMapSew nodes, polyContourProjection on a grid, polyForceUV -unitize,
polyPinUV -q, polyFlipUV on UVs, Bezier anchor presets / tangent options (values from Maya 2027, parity rows 859-865,
1018-1021, 1229-1255)."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
rmb_nodes = import_module(kit.MODULE + ".marking.rmb_nodes")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _inputs(name):
    return [n[0] for n in rmb_nodes.input_nodes(bpy.data.objects[name])]


def _face_uvs(name, fi):
    me = bpy.data.objects[name].data
    layer = me.uv_layers.active
    return [tuple(round(c, 4) for c in layer.data[li].uv) for li in me.polygons[fi].loop_indices]


def test_delete_merge_sew():
    _new()
    c = cmds.polyCube(n="box")[0]
    assert cmds.polyMapDel(c + ".f[0]") == ["polyMapDel1"]
    assert cmds.polyEvaluate(c, uvcoord=True) == 14, "Maya 2027: 14 UVs left"
    g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
    cmds.polyMapDel(g + ".f[*]")
    assert cmds.polyEvaluate(g, uvcoord=True) == 0
    g = cmds.polyPlane(n="grid2", w=4, h=4, sx=4, sy=4)[0]
    cmds.polyMapCut(g + ".e[12]")
    assert cmds.polyMergeUV(g + ".map[*]", distance=0.01) == ["polyMergeUV1"]
    assert cmds.polyEvaluate(g, uvcoord=True) == 25
    g = cmds.polyPlane(n="grid3", w=4, h=4, sx=4, sy=4)[0]
    cmds.polyMapCut(g + ".e[12]")
    assert cmds.polyMapSew(g + ".e[12]") == ["polyMapSew1"]
    assert cmds.polyEvaluate(g, uvcoord=True) == 25
    assert _inputs(g)[:2] == ["polyMapSew1", "polyMapCut2"]


def test_contour_unitize_pin_flip():
    _new()
    g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
    assert cmds.polyContourProjection(g + ".f[*]") == ["polyContourProj1"]
    assert _face_uvs(g, 0) == [(0.0, 1.0), (0.0, 0.75), (0.25, 0.75), (0.25, 1.0)], "Maya 2027 (row 865)"
    bump = cmds.polyPlane(n="bump", sx=4, sy=4)[0]
    cmds.move(0, 0.5, 0, bump + ".vtx[12]", r=True)
    cmds.polyContourProjection(bump + ".f[*]")
    assert _face_uvs(bump, 1)[2] == (0.2, 0.5), "a bump counts 1.5 x its flat neighbours: Maya 2027 (row 1233)"
    s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
    cmds.polyForceUV(s + ".f[*]", unitize=True)
    assert _inputs(s)[0] == "polyTweakUV1"
    assert _face_uvs(s, 0) == [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
    b = cmds.polyCube(n="box")[0]
    cmds.polyPinUV(b + ".map[0:3]", value=1)
    cmds.polyPinUV(b + ".map[0:1]", operation=1)
    assert cmds.polyPinUV(b + ".map[0:5]", q=True, value=True) == [0.0, 0.0, 1.0, 1.0, 0.0, 0.0]
    cmds.polyPinUV(b + ".map[0:5]", operation=2)
    assert cmds.polyPinUV(b + ".map[0:5]", q=True, value=True) == [0.0] * 6
    assert cmds.polyFlipUV(b + ".map[*]", flipType=0) == ["polyFlipUV1"]
    assert _face_uvs(b, 4)[1] == (0.0, 0.0), "about the UVs' middle (u 0.5): Maya 2027 (row 1234)"


def _cvs(crv):
    return [tuple(round(c, 4) for c in cmds.pointPosition(crv + ".cv[%d]" % i)) for i in range(7)]


def test_bezier_anchors():
    _new()
    crv = cmds.curve(n="bz", bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 3, 0), (3, 0, 0), (4, 1, 0), (5, -2, 0),
                                                 (6, 0, 0)])
    cmds.select(crv + ".cv[3]")
    cmds.bezierAnchorState(smooth=True)
    assert _cvs(crv)[2:5] == [(0.7639, 2.2361, 0.0), (3.0, 0.0, 0.0), (4.0, -1.0, 0.0)], "Maya 2027 (row 1020)"
    cmds.bezierAnchorState(even=True)
    a, b = _cvs(crv)[2], _cvs(crv)[4]
    assert abs((a[0] - 3) ** 2 + a[1] ** 2 - (b[0] - 3) ** 2 - b[1] ** 2) < 1e-3
    cmds.bezierAnchorPreset(preset=2)
    assert _cvs(crv)[2:5] == [(3.0, 0.0, 0.0)] * 3, "Corner: the tangents onto the anchor"
    cmds.bezierAnchorPreset(preset=0)
    assert _cvs(crv)[2:5] == [(3.0, 0.0, 0.0)] * 3, "Bezier on a collapsed corner: unchanged, like Maya (row 1019)"
