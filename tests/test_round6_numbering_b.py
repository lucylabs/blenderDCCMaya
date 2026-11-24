"""Maya numbering, round 6: Add Divisions linear (polySubdivideFacet -sbm 1), Offset Edge Loop (polyDuplicateEdge)
and Smooth Mesh Preview to Polygons (OpenSubdiv order). Expected ids are Maya 2027's (parity 47, 699, 700, 467)."""

from importlib import import_module

import bpy

import kit

runner = import_module(kit.MODULE + ".command_line.runner")
cmds = import_module(kit.MODULE + ".command_line.cmds_shim")
smooth_osd = import_module(kit.MODULE + ".operators.smooth_osd")


def _new():
    runner.reset()
    runner.run("cmds.file(new=True, force=True)", remember=False)


def _faces(name):
    return [list(p.vertices) for p in bpy.data.objects[name].data.polygons]


def _edges(name):
    return [tuple(e.vertices) for e in bpy.data.objects[name].data.edges]


def _same_edges(got, want):
    assert [frozenset(e) for e in got] == [frozenset(e) for e in want], got


def test_add_divisions_linear_maya_ids():
    _new()
    cube = cmds.polyCube()[0]
    cmds.polySubdivideFacet(cube + ".f[1]", subdMethod=1, divisionsU=2, divisionsV=3, mode=0, ch=1)
    assert _faces(cube) == [[0, 1, 3, 13, 2], [2, 13, 14, 10], [4, 12, 5, 7, 6], [6, 7, 1, 0], [1, 7, 5, 9, 8, 3],
                            [6, 0, 2, 10, 11, 4], [12, 15, 9, 5], [8, 14, 13, 3], [9, 15, 14, 8], [11, 15, 12, 4],
                            [10, 14, 15, 11]], _faces(cube)
    _same_edges(_edges(cube), [(0, 1), (2, 13), (4, 12), (6, 7), (0, 2), (1, 3), (2, 10), (3, 8), (4, 6), (5, 7),
                               (6, 0), (7, 1), (8, 9), (9, 5), (10, 11), (11, 4), (12, 5), (13, 3), (13, 14),
                               (14, 15), (15, 12), (14, 8), (15, 9), (15, 11), (14, 10)])


def test_offset_edge_loop_single_edge_maya_ids():
    _new()
    pl = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]
    cmds.polyDuplicateEdge(pl + ".e[3]", of=0.25)
    assert _faces(pl) == [[0, 9, 10, 3], [12, 2, 5, 11], [3, 10, 7, 6], [11, 5, 8, 7], [9, 1, 4, 10],
                          [7, 10, 4, 11], [1, 12, 11, 4]], _faces(pl)
    _same_edges(_edges(pl), [(0, 9), (0, 3), (1, 12), (1, 4), (2, 5), (3, 10), (3, 6), (4, 11), (5, 8), (6, 7),
                             (7, 8), (9, 1), (10, 4), (9, 10), (10, 7), (11, 5), (7, 11), (12, 2), (11, 12)])


def test_offset_edge_loop_closed_maya_ids():
    _new()
    cyl = cmds.polyCylinder(sx=8, sy=2, n="cyl")[0]
    cmds.polyDuplicateEdge(cyl + ".e[8:15]", of=0.5)
    faces = _faces(cyl)
    assert faces[0] == [0, 1, 31, 24] and faces[8] == [39, 32, 17, 16], faces[:9]
    assert faces[18] == [25, 24, 8, 15] and faces[25] == [24, 31, 9, 8], faces[18:26]
    assert faces[26] == [9, 10, 33, 32] and faces[33] == [8, 9, 32, 39], faces[26:]
    edges = [frozenset(e) for e in _edges(cyl)]
    assert edges[40:43] == [frozenset((24, 8)), frozenset((25, 15)), frozenset((24, 25))], edges[40:43]
    assert edges[-1] == frozenset((39, 32)), edges[-1]


def test_smooth_preview_to_polygons_osd_order():
    """Level 2 of Maya's cube in OpenSubdiv's order: first block, first faces and edges."""
    from mathutils import Vector
    pts = [Vector(p) for p in ((-0.5, -0.5, 0.5), (0.5, -0.5, 0.5), (-0.5, 0.5, 0.5), (0.5, 0.5, 0.5),
                               (-0.5, 0.5, -0.5), (0.5, 0.5, -0.5), (-0.5, -0.5, -0.5), (0.5, -0.5, -0.5))]
    faces = [[0, 1, 3, 2], [2, 3, 5, 4], [4, 5, 7, 6], [6, 7, 1, 0], [1, 7, 5, 3], [6, 0, 2, 4]]
    edges = [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (5, 7), (6, 0), (7, 1)]
    P, F, E = smooth_osd.order((pts, faces, edges), 2)
    assert (len(P), len(F), len(E)) == (98, 96, 192)
    assert F[:4] == [[0, 74, 26, 81], [74, 14, 50, 26], [26, 50, 20, 53], [81, 26, 53, 17]], F[:4]
    assert F[15] == [80, 29, 79, 2], F[15]
    assert E[:4] == [(0, 74), (74, 14), (14, 75), (75, 1)] and E[48:51] == [(74, 26), (26, 81), (14, 50)], E[:51]
    assert (P[8] - Vector((-0.3216, 0.3216, 0.0))).length < 1e-4, P[8]      # level 0 edge e6's point
    assert (P[20] - Vector((0.0, 0.0, 0.4392))).length < 1e-4, P[20]       # face 0's point
    assert smooth_osd.order((pts, faces, edges), 3) is None
