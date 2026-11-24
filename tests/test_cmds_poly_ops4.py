"""maya.cmds look-alike, batch-6 modeling parity (command_line/cmds_poly_ops4.py): Spin Edge with Maya's numbering,
Transform Component world values in Maya axes, Slide Edge adding up per edge, Merge Edge, Cut Faces, Project Curve,
Transfer Attributes positions, empty UV sets, polySelectConstraint, Lock Normals that survive moved vertices,
Freeze Transformations with normals, polySmooth continuity / linear numbering and polyInfo."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
rmb_nodes = import_module(kit.MODULE + ".marking.rmb_nodes")


def _new():
    prefs = bpy.context.preferences.addons[kit.MODULE].preferences
    if prefs.display_up_axis != 'Y':        # the numbers below are Maya's (Y up), like the parity harness
        prefs.display_up_axis = 'Y'
        import_module(kit.MODULE + ".preferences").apply_up_axis(prefs)
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _inputs(name):
    return [n[0] for n in rmb_nodes.input_nodes(bpy.data.objects[name])]


def _faces(name):
    return [list(p.vertices) for p in bpy.data.objects[name].data.polygons]


def _close(a, b, tol=1e-4):
    return all(abs(x - y) < tol for x, y in zip(a, b)), (a, b)


def test_spin_edge_numbering_and_direction():
    _new()
    m = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]
    assert cmds.polySpinEdge(m + ".e[3]", offset=1) == ["polySpinEdge1"]
    assert _faces(m)[:2] == [[2, 3, 0, 1], [3, 2, 5, 4]], _faces(m)
    assert sorted(bpy.data.objects[m].data.edges[3].vertices) == [2, 3]
    _new()
    m = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]
    cmds.polySpinEdge(m + ".e[3]", offset=1, rev=True)
    assert _faces(m)[:2] == [[0, 5, 4, 3], [5, 0, 1, 2]], _faces(m)


def test_move_vertex_world_translate_is_maya_axes():
    _new()
    m = cmds.polyCube(n="box")[0]
    before = cmds.pointPosition(m + ".vtx[2]")
    node = cmds.polyMoveVertex(m + ".vtx[2]", t=(0, 1, 0))
    assert node and node[0].startswith("polyMoveVertex")
    ok, info = _close(cmds.pointPosition(m + ".vtx[2]"), (before[0], before[1] + 1, before[2]))
    assert ok, info
    _new()
    m = cmds.polyCube(n="box")[0]
    ids = list(bpy.data.objects[m].data.polygons[1].vertices)
    pts = [cmds.pointPosition(f"{m}.vtx[{i}]") for i in ids]
    c = [(min(p[k] for p in pts) + max(p[k] for p in pts)) / 2 for k in range(3)]
    cmds.polyMoveFacet(m + ".f[1]", s=(2, 3, 4), pvt=c)
    for i, p in zip(ids, pts):
        want = [c[k] + (p[k] - c[k]) * (2, 3, 4)[k] for k in range(3)]
        ok, info = _close(cmds.pointPosition(f"{m}.vtx[{i}]"), want)
        assert ok, info


def test_slide_edge_adds_up_per_edge():
    _new()
    m = cmds.polyPlane(w=2, h=2, sx=2, sy=3, n="pl")[0]
    cmds.polySlideEdge(m + ".e[3]", m + ".e[8]", m + ".e[13]", ed=0.25, d=1)
    assert abs(cmds.pointPosition(m + ".vtx[1]")[0] + 0.25) < 1e-4
    assert abs(cmds.pointPosition(m + ".vtx[4]")[0] + 0.5) < 1e-4, "an end of two slid edges moves twice"
    assert _inputs(m) == ["polyPlane1"], "no node, the creation node stays"


def test_merge_edge_and_cut():
    _new()
    a = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n="pa")[0]
    b = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n="pb")[0]
    cmds.move(1.5, 0, 0, b)
    m = cmds.polyUnite(a, b, ch=False, n="merged")[0]
    assert cmds.polyMergeEdge(m, fe=2, se=5, mm=0) == ["polyMergeEdge1"]
    assert cmds.polyEvaluate(m, v=True, e=True, f=True) == {"vertex": 6, "edge": 7, "face": 2}
    assert _faces(m) == [[0, 1, 3, 2], [1, 4, 5, 3]], _faces(m)
    _new()
    m = cmds.polyCube(n="box")[0]
    assert cmds.polyCut(m, pc=(0, 0.2, 0), ro=(0, 0, 20)) == ["polyCut1"]
    assert cmds.polyEvaluate(m, v=True, f=True) == {"vertex": 12, "face": 10}
    assert _inputs(m) == ["polyCut1", "polyCube1"]
    _new()
    m = cmds.polyCube(n="box")[0]
    cmds.polyCut(m, pc=(0, 0.1, 0), ro=(90, 0, 0), df=True)
    assert cmds.polyEvaluate(m, v=True, f=True) == {"vertex": 8, "face": 5}
    assert max(cmds.pointPosition(f"{m}.vtx[{i}]")[1] for i in range(8)) < 0.1 + 1e-4


def test_project_curve():
    _new()
    m = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]
    c = cmds.curve(d=1, p=[(-1.5, 2, -1.5), (1.5, 2, 1.5)], n="line")
    out = cmds.polyProjectCurve(m, c, d=(0, -1, 0))
    assert out == ["polyProjectionCurve1", "polyProjectCurve1"], out
    curve = bpy.data.objects["polyProjectionCurve1_1"]
    assert curve.parent.name == "polyProjectionCurve1" and len(curve.data.splines[0].points) == 5


def test_transfer_positions_keeps_the_source_history_upstream():
    _new()
    src = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="src")[0]
    cmds.move(0, 1, 0, src + ".vtx[12]", r=True)
    dst = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="dst")[0]
    cmds.move(0, 0, 6, dst)
    assert cmds.transferAttributes(src, dst, pos=1, spa=3) == ["transferAttributes1"]
    ok, info = _close(cmds.pointPosition(dst + ".vtx[12]"), (0, 1, 6))
    assert ok, info
    assert _inputs(dst) == ["transferAttributes1", "polyPlane2", "polyPlane1"], _inputs(dst)
    _new()
    src = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="src")[0]
    cmds.move(0, 1, 0, src + ".vtx[12]", r=True)
    dst = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="dst")[0]
    assert cmds.polyTransfer(dst, ao=src, v=True) == ["polyTransfer1"]
    assert abs(cmds.pointPosition(dst + ".vtx[12]")[1] - 1) < 1e-4


def test_uv_sets():
    _new()
    m = cmds.polyCube(n="box")[0]
    assert cmds.polyUVSet(m, create=True, uvSet="map2") == ["map2"]
    assert cmds.polyUVSet(m, q=True, allUVSets=True) == ["map1", "map2"]
    assert cmds.polyUVSet(m, q=True, currentUVSet=True) == ["map1"], "the current set stays"
    cmds.polyUVSet(m, currentUVSet=True, uvSet="map2")
    assert cmds.polyEvaluate(m, uv=True) == 0, "a new set is empty"
    cmds.polyUVSet(m, copy=True, uvSet="map1", newUVSet="map3")
    cmds.polyUVSet(m, rename=True, uvSet="map3", newUVSet="copied")
    cmds.polyUVSet(m, delete=True, uvSet="map2")
    assert cmds.polyUVSet(m, q=True, allUVSets=True) == ["map1", "copied"]
    assert _inputs(m)[:3] == ["deleteUVSet1", "copyUVSet1", "createUVSet1"], _inputs(m)


def test_select_constraint():
    _new()
    m = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]
    cmds.select(m)
    cmds.polySelectConstraint(m=3, t=0x8000, w=1)
    assert len(cmds.ls(sl=True, fl=True)) == 16
    assert cmds.polySelectConstraint(q=True, w=True) == 1
    cmds.polySelectConstraint(dis=True)
    assert cmds.polySelectConstraint(q=True, w=True) == 0
    cmds.select(m)
    cmds.polySelectConstraint(m=3, t=1, w=2)
    assert cmds.ls(sl=True) == ["pl.vtx[6:8]", "pl.vtx[11:13]", "pl.vtx[16:18]"], cmds.ls(sl=True)
    cmds.polySelectConstraint(dis=True)
    _new()
    m = cmds.polySphere(r=1, sx=8, sy=6, n="ball")[0]
    cmds.select(m)
    cmds.polySelectConstraint(m=3, t=8, sz=1)
    assert len(cmds.ls(sl=True, fl=True)) == 16
    cmds.select(m)
    cmds.polySelectConstraint(m=3, t=1, sz=0, order=1, orb=(8, 8))
    assert cmds.ls(sl=True) == ["ball.vtx[40:41]"]
    cmds.polySelectConstraint(dis=True)


def test_lock_normals_survive_moves():
    _new()
    m = cmds.polyCube(n="box")[0]
    assert cmds.polyNormalPerVertex(m + ".vtx[0:3]", fn=True) == ["polyNormalPerVertex1"]
    before = cmds.polyNormalPerVertex(m + ".vtx[2]", q=True, xyz=True)
    cmds.move(0, 0.5, 0, m + ".vtx[2]", r=True)
    locked = cmds.polyNormalPerVertex(m + ".vtx[0:7]", q=True, fn=True)
    assert locked == [True] * 12 + [False] * 12, locked
    ok, info = _close(cmds.polyNormalPerVertex(m + ".vtx[2]", q=True, xyz=True), before)
    assert ok, "locked normals stay as they were: " + str(info)
    cmds.polyNormalPerVertex(m + ".vtx[0:3]", ufn=True)
    assert not any(cmds.polyNormalPerVertex(m + ".vtx[0:7]", q=True, fn=True))
    assert _inputs(m) == ["polyNormalPerVertex1", "polyCube1"], "Maya edits the node right below"
    _new()
    m = cmds.polyCube(n="box")[0]
    cmds.rotate(30, 20, 0, m)
    cmds.scale(2, 1, 0.5, m)
    cmds.makeIdentity(m, apply=True, t=1, r=1, s=1, n=1)
    assert cmds.polyNormalPerVertex(m + ".vtx[0]", q=True, fn=True) == [True, True, True]
    _new()
    m = cmds.polyCube(n="box")[0]
    cmds.scale(2, 2, 2, m)
    cmds.makeIdentity(m, apply=True, t=1, r=1, s=1, n=2)
    assert cmds.polyNormalPerVertex(m + ".vtx[0]", q=True, fn=True) == [False, False, False], "rigid: not frozen"


def test_smooth_continuity_and_linear_numbering():
    _new()
    m = cmds.polyCube(n="box")[0]
    corner = cmds.pointPosition(m + ".vtx[0]")
    cmds.polySmooth(m, mth=0, dv=1, c=0.0)
    ok, info = _close(cmds.pointPosition(m + ".vtx[0]"), corner)
    assert ok, "continuity 0 only subdivides: " + str(info)
    _new()
    m = cmds.polyCube(n="box")[0]
    cmds.polySmooth(m, mth=1, sl=2)
    assert cmds.polyEvaluate(m, v=True, f=True) == {"vertex": 98, "face": 96}
    _new()
    m = cmds.polyCube(n="box")[0]
    cmds.polySmooth(m, mth=1, dv=1)
    assert _faces(m)[0] == [0, 19, 25, 15], _faces(m)[0]


def test_poly_info_and_offset_edge_loop():
    _new()
    m = cmds.polyCube(n="box")[0]
    assert cmds.polyInfo(m + ".f[0]", fv=True) == ["FACE      0:      0      1      3      2 \n"]
    assert cmds.polyInfo(m + ".e[0]", ev=True)[0].startswith("EDGE      0:      0      1  ")
    assert cmds.polyInfo(m, nme=True) == []
    _new()
    m = cmds.polyCylinder(sx=8, sy=2, n="cyl")[0]
    assert cmds.polyDuplicateEdge(m + ".e[8:15]", of=0.5)
    assert cmds.polyEvaluate(m, f=True) == 34
