"""maya.cmds look-alike, parity round 7b (command_line/cmds_r7b_ops.py and kit fixes): polyUnsmooth (Mesh > Unsmooth,
operators/poly_unsmooth.py), Edit Mesh > Detach numbering on a vertex, CreateJiggleDeformer selecting jiggle1Cache,
Set Keyframe for Vertex Color's animCurves in ls / listHistory. The expected values are Maya 2027's (parity goldens
831, 834, 583, 1511)."""

from importlib import import_module

import bpy

import kit

cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
runner = import_module(kit.MODULE + ".command_line.runner")

UP_AXIS = 'Y'


def _new():
    runner.reset()
    cmds.file(new=True, force=True)


def _corner_uvs(me):
    data = me.uv_layers.active.uv
    return sorted((me.loops[li].vertex_index, round(data[li].vector[0], 4), round(data[li].vector[1], 4))
                  for p in me.polygons for li in p.loop_indices)


def test_unsmooth_gives_back_the_cube_and_its_uvs():
    _new()
    c = cmds.polyCube(n="box")[0]
    before = _corner_uvs(bpy.data.objects[c].data)
    cmds.polySmooth(c)
    corner = bpy.data.objects[c].data.vertices[0].co.copy()
    assert cmds.polyUnsmooth(c, divisionLevels=1) == ["polyUnsmooth1"]
    assert cmds.polyEvaluate(c, v=True, f=True) == {"vertex": 8, "face": 6}
    me = bpy.data.objects[c].data
    assert _corner_uvs(me) == before                      # Maya: the UV layout of before the smooth
    assert (me.vertices[0].co - corner).length < 1e-6     # the corners stay where the smooth put them
    hist = cmds.listHistory(c)
    assert hist.index("polyUnsmooth1") < hist.index("polySmoothFace1") < hist.index("polyCube1")


def test_unsmooth_leaves_a_mesh_that_is_no_smoothed_mesh():
    _new()
    c = cmds.polySphere(n="ball", sx=6, sy=4)[0]          # triangles at the poles: not one smoothing level
    n = len(bpy.data.objects[c].data.vertices)
    try:
        cmds.polyUnsmooth(c)
    except RuntimeError:
        pass
    assert len(bpy.data.objects[c].data.vertices) == n


def test_detach_vertex_numbering():
    _new()
    c = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]
    cmds.select(c + ".vtx[4]")
    cmds.DetachComponent()
    me = bpy.data.objects[c].data
    faces = [list(p.vertices) for p in me.polygons[:4]]
    assert faces == [[0, 1, 27, 3], [1, 2, 5, 28], [3, 4, 7, 6], [26, 5, 8, 7]], faces
    edges = [sorted(me.edges[i].vertices) for i in (2, 17, 48, 49, 50, 51)]
    assert edges == [[3, 4], [1, 28], [7, 26], [3, 27], [1, 27], [5, 26]], edges


def test_jiggle_selects_its_cache_node():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.select(c)
    cmds.CreateJiggleDeformer()
    assert cmds.ls(sl=True) == ["jiggle1Cache"]
    assert cmds.nodeType("jiggle1Cache") == "diskCache" and cmds.objExists("jiggle1Cache")


def test_vertex_colour_keys_are_animcurves_in_history():
    _new()
    c = cmds.polyCube(n="box")[0]
    cmds.polyColorPerVertex(c + ".vtx[0]", rgb=(1, 0, 0), colorDisplayOption=True)
    cmds.currentTime(5)
    cmds.select(c + ".vtx[0]")
    cmds.SetKeyframeForVertexColor()
    base = "polyColorPerVertex1_vertexColor_0__vertexFaceColor_"
    want = [base + "%d__%s" % (f, ch) for f in (0, 3, 5)
            for ch in ("vertexFaceColorR", "vertexFaceColorG", "vertexFaceColorB", "vertexFaceAlpha")]
    assert sorted(cmds.ls(type="animCurve")) == sorted(want)
    hist = cmds.listHistory(c)
    assert [h for h in hist if h.startswith(base)] == want, hist
    assert cmds.nodeType(want[0]) == "animCurveTU"
