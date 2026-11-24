"""maya.cmds look-alike: component editing, UV and material assignment commands (command_line/cmds_poly_ops2.py,
cmds_uv_ops.py) run through the kit's menu operators: returned history node names, the counts Maya gives, -ch 0,
unknown flags, polyCrease / polyEditUV queries and ``sets -forceElement`` on faces."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
rmb_nodes = import_module(kit.MODULE + ".marking.rmb_nodes")


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _inputs(name):
    """Channel Box INPUTS, newest first (cmds.listHistory doesn't list the noted nodes yet)."""
    return [n[0] for n in rmb_nodes.input_nodes(bpy.data.objects[name])]


def _counts(name):
    me = bpy.data.objects[name].data
    return len(me.vertices), len(me.edges), len(me.polygons)


def test_component_commands_return_maya_nodes():
    _new()
    cube = cmds.polyCube()[0]
    assert cmds.polyMergeVertex(cube + ".vtx[2:5]", d=1000) == ["polyMergeVert1"]
    assert _counts(cube) == (5, 8, 5), _counts(cube)
    cube = cmds.polyCube()[0]
    assert cmds.polyCollapseEdge(cube + ".e[1]") == ["polyCollapseEdge1"]
    assert _counts(cube)[0] == 7
    assert _inputs(cube)[:2] == ["polyCollapseEdge1", "polyCube2"]
    plane = cmds.polyPlane(sx=2, sy=1)[0]
    assert cmds.polyDelEdge(plane + ".e[3]", cv=True) == ["polyDelEdge1"]
    assert _counts(plane) == (4, 4, 1), _counts(plane)
    tri = cmds.polyPlane(sx=1, sy=1)[0]
    cmds.polyTriangulate(tri)
    assert cmds.polyFlipEdge(tri + ".e[4]") is None, "Maya returns nothing"
    assert _inputs(tri)[0] == "polyFlipEdge1"
    cube = cmds.polyCube()[0]
    assert cmds.polyChipOff(cube + ".f[1]", dup=False, ty=0.5) == ["polyChipOff1"]
    assert _counts(cube) == (12, 16, 6), _counts(cube)
    cube = cmds.polyCube()[0]
    assert cmds.polySplit(cube, ip=[(0, 0.5), (1, 0.5)]) == ["polySplit1"]
    assert _counts(cube) == (10, 15, 7), _counts(cube)
    cube = cmds.polyCube()[0]
    assert cmds.polySubdivideFacet(cube + ".f[1]", sbm=1, duv=2, dvv=3) == ["polySubdFace1"]
    assert _counts(cube) == (16, 25, 11), _counts(cube)


def test_history_off_and_flags():
    _new()
    cube = cmds.polyCube()[0]
    assert cmds.polyPoke(cube + ".f[1]", ch=False) == []
    assert _counts(cube) == (9, 16, 9)
    try:
        cmds.polyPoke(cube + ".f[0]", bogus=1)
    except TypeError as err:
        assert "Invalid flag" in str(err)
    else:
        raise AssertionError("an unknown flag must fail")
    try:
        cmds.polyPoke(cube + ".e[0]")
    except RuntimeError as err:
        assert "is not a face" in str(err)
    else:
        raise AssertionError("edges given to polyPoke must fail")


def test_separate_and_crease():
    _new()
    a = cmds.polyCube()[0]
    b = cmds.polyCube()[0]
    cmds.move(2, 0, 0, b)
    merged = cmds.polyUnite(a, b)[0]
    parts = cmds.polySeparate(merged)
    assert parts[-1] == "polySeparate1" and len(parts) == 3, parts
    # Maya: the pieces, then transform3 (the shape before, the pieces' hidden history input)
    assert cmds.listRelatives(merged, children=True) == parts[:2] + ["transform3"]
    cube = cmds.polyCube()[0]
    assert cmds.polyCrease(cube + ".e[1]", cube + ".e[2]", value=2) is None
    assert [round(v, 4) for v in cmds.polyCrease(cube + ".e[1:2]", q=True, value=True)] == [2.0, 2.0]


def test_uv_commands():
    _new()
    plane = cmds.polyPlane(sx=2, sy=2)[0]
    before = cmds.polyEditUV(plane + ".map[4]", q=True)
    cmds.polyEditUV(plane + ".map[4]", u=0.2, v=0.1)
    after = cmds.polyEditUV(plane + ".map[4]", q=True)
    assert abs(after[0] - before[0] - 0.2) < 1e-6 and abs(after[1] - before[1] - 0.1) < 1e-6, (before, after)
    assert "polyTweakUV1" in _inputs(plane)
    cube = cmds.polyCube()[0]
    assert cmds.polyMapCut(cube + ".e[1]") == ["polyMapCut1"]
    assert cmds.polyLayoutUV(cube) == ["polyLayoutUV1"]


def test_sets_force_element_on_faces():
    _new()
    cube = cmds.polyCube()[0]
    red = cmds.shadingNode("lambert", asShader=True, name="redMat")
    blue = cmds.shadingNode("blinn", asShader=True, name="blueMat")
    sg_r = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name="redMatSG")
    sg_b = cmds.sets(renderable=True, noSurfaceShader=True, empty=True, name="blueMatSG")
    cmds.connectAttr(red + ".outColor", sg_r + ".surfaceShader")
    cmds.connectAttr(blue + ".outColor", sg_b + ".surfaceShader")
    cmds.sets(cube, e=True, forceElement=sg_r)
    cmds.sets(cube + ".f[0:1]", e=True, forceElement=sg_b)
    ob = bpy.data.objects[cube]
    mats = [ob.material_slots[p.material_index].material.name for p in ob.data.polygons]
    assert mats == ["blueMat", "blueMat", "redMat", "redMat", "redMat", "redMat"], mats
    cmds.select(cube)
    cmds.hyperShade(assign=blue)
    mats = {ob.material_slots[p.material_index].material.name for p in ob.data.polygons}
    assert mats == {"blueMat"}, mats
