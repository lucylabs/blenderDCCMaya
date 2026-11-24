"""maya.cmds look-alike, batch-4 modeling parity: pointPosition / displaySmoothness / polyEditEdgeFlow / polyClean /
polyRemesh / polyRetopo / xform -q on components (command_line/cmds_poly_ops3.py), extrusion lengths on a scaled
object, faces touching at a corner extruded apart, the n-gon fan of Triangulate, Soften/Harden at the angle itself,
moved points keeping the creation node (polyTweak), Instance to Object and Smooth Mesh Preview to Polygons."""

from importlib import import_module

import bmesh
import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
rmb_nodes = import_module(kit.MODULE + ".marking.rmb_nodes")


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _inputs(name):
    return [n[0] for n in rmb_nodes.input_nodes(bpy.data.objects[name])]


def _counts(name):
    me = bpy.data.objects[name].data
    return len(me.vertices), len(me.edges), len(me.polygons)


def _close(a, b, tol=1e-4):
    return all(abs(x - y) < tol for x, y in zip(a, b)), (a, b)


def test_point_position_and_component_xform():
    _new()
    cube = cmds.polyCube()[0]
    cmds.move(3, 0, 0, cube)
    world = cmds.pointPosition(cube + ".vtx[0]")
    local = cmds.pointPosition(cube + ".vtx[0]", local=True)
    ok, why = _close([w - lo for w, lo in zip(world, local)], (3, 0, 0))
    assert ok, why
    assert all(abs(abs(x) - 0.5) < 1e-4 for x in local), local
    pts = cmds.xform(cube + ".vtx[0:1]", q=True, ws=True, t=True)
    assert len(pts) == 6 and _close(pts[:3], world)[0], (pts, world)
    assert len(cmds.xform(cube + ".f[0]", q=True, t=True)) == 12
    ok, why = _close(cmds.xform(cube, q=True, ws=True, t=True), (3, 0, 0))   # objects as before
    assert ok, why


def test_display_smoothness_and_edge_flow():
    _new()
    cube = cmds.polyCube()[0]
    cmds.displaySmoothness(cube, polygonObject=3)
    assert cmds.displaySmoothness(cube, q=True, po=True) == [3]
    cmds.displaySmoothness(cube, polygonObject=1)
    assert cmds.displaySmoothness(cube, q=True, po=True) == [1]
    cyl = cmds.polyCylinder(r=1, h=2, sx=8, sy=2)[0]
    cmds.scale(1.5, 1, 1.5, cyl + ".vtx[0:7]", cyl + ".vtx[16:23]", relative=True)
    assert cmds.polyEditEdgeFlow([cyl + ".e[%d]" % i for i in range(8, 16)], adjustEdgeFlow=1) == \
        ["polyEditEdgeFlow1"]
    # moved points keep the creation node; the next node gets a polyTweak under it (Maya)
    assert _inputs(cyl)[:3] == ["polyEditEdgeFlow1", "polyTweak1", "polyCylinder1"], _inputs(cyl)


def test_clean_remesh_retopo():
    _new()
    plane = cmds.polyPlane(sx=2, sy=2)[0]
    assert cmds.polyClean(plane, ce=True, cv=True) == ["polyClean1"]
    assert _counts(plane) == (9, 12, 4)
    cube = cmds.polyCube(w=2, h=2, d=2)[0]
    assert cmds.polyRemesh(cube) == ["polyRemesh1"]
    assert all(len(p.vertices) == 3 for p in bpy.data.objects[cube].data.polygons)
    assert cmds.polyEvaluate(cube, face=True) > 6
    assert _counts(cube) == (50, 144, 96)          # Maya 2027 (probes/p56): edges split to <= 1 cm
    small = cmds.polyCube(w=1, h=1, d=1)[0]
    cmds.polyRemesh(small)
    assert _counts(small) == (14, 36, 24)
    flat = cmds.polyPlane(w=2, h=2, sx=4, sy=4)[0]
    cmds.polyRemesh(flat)
    assert _counts(flat) == (25, 56, 32)           # short edges: triangulated only
    s = cmds.polySphere(sx=20, sy=20)[0]
    assert cmds.polyRetopo(s, targetFaceCount=200) == ["polyRetopo1"]
    assert 100 <= cmds.polyEvaluate(s, face=True) <= 300


def test_extrude_on_scaled_object_uses_world_lengths():
    """polyExtrudeFacet -ltz 2.5 on a cube scaled 0.3: the face goes 2.5 out in world space (Maya), not 0.75."""
    _new()
    cube = cmds.polyCube()[0]
    cmds.scale(0.3, 0.3, 0.3, cube)
    cmds.polyExtrudeFacet(cube + ".f[1]", localTranslateZ=2.5)
    bb = cmds.exactWorldBoundingBox(cube)
    assert any(abs(abs(x) - 2.65) < 1e-4 for x in bb), bb


def test_extrude_corner_touching_faces_apart():
    """Two diagonal faces of a 2x2 plane share only the centre: Maya gives each its own new centre vertex."""
    _new()
    pl = cmds.polyPlane(w=4, h=4, sx=2, sy=2)[0]
    cmds.polyExtrudeFacet(pl + ".f[0]", pl + ".f[3]", localTranslateZ=1)
    assert cmds.polyEvaluate(pl, vertex=True) == 17


def test_triangulate_fan_and_soften_at_angle():
    _new()
    c = cmds.polyCylinder(sx=12, sy=1)[0]
    cmds.delete(c + ".f[13]")
    cmds.polyCloseBorder(c)
    n = cmds.polyEvaluate(c, face=True)
    cmds.polyTriangulate("%s.f[%d]" % (c, n - 1))
    me = bpy.data.objects[c].data
    tris = [list(p.vertices) for p in me.polygons if len(p.vertices) == 3]
    hub = tris[0][2]
    assert all(t[2] == hub for t in tris), tris          # one fan from the cap's last corner
    c2 = cmds.polyCylinder(sx=12, sy=1)[0]
    cmds.polySoftEdge(c2, angle=30)
    bm = bmesh.new()
    bm.from_mesh(bpy.data.objects[c2].data)
    soft = [e for e in bm.edges if len(e.link_faces) == 2 and e.smooth]
    bm.free()
    assert not soft, f"{len(soft)} edges soft: the 30 degree side edges stay hard at -angle 30 (Maya)"


def test_instance_to_object_and_preview_to_polygons():
    _new()
    c = cmds.polyCube(n="c")[0]
    inst = cmds.instance(c, n="c_inst")[0]
    cmds.select(inst)
    assert bpy.ops.allset.instance_to_object() == {'FINISHED'}
    assert bpy.data.objects[inst].data is not bpy.data.objects[c].data
    before = cmds.pointPosition(inst + ".vtx[0]")
    cmds.move(0, 1, 0, c + ".vtx[0]", r=True)
    ok, why = _close(cmds.pointPosition(inst + ".vtx[0]"), before)       # the copy no longer follows
    assert ok, why
    b = cmds.polyCube(n="b")[0]
    cmds.displaySmoothness(b, polygonObject=3)
    cmds.select(b)
    assert bpy.ops.allset.smooth_to_polygons() == {'FINISHED'}
    assert cmds.polyEvaluate(b, vertex=True, face=True) == {"vertex": 98, "face": 96}
    assert _inputs(b)[0].startswith("polySmoothFace"), _inputs(b)
    ok, why = _close(cmds.exactWorldBoundingBox(b)[3:], (0.4392, 0.4392, 0.4392), 1e-3)
    assert ok, why
