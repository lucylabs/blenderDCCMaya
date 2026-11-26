"""polyUnsmooth face / edge order: smoothed meshes (cube, plane 2x1, cylinder) before and after, face-vertex lists."""
from mhelp import *
def fv(s):
    f = om.MFnMesh(om.MSelectionList().add(s).getDagPath(0))
    faces = [list(f.getPolygonVertices(i)) for i in range(f.numPolygons)]
    edges = [list(f.getEdgeVertices(i)) for i in range(f.numEdges)]
    pts = [[round(c, 4) for c in (p.x, p.y, p.z)] for p in f.getPoints()]
    return dict(f=faces, e=edges, p=pts)
for tag, mk in (('cube', lambda: cmds.polyCube(n='b')[0]),
                ('plane', lambda: cmds.polyPlane(n='b', sx=2, sy=1)[0]),
                ('cyl', lambda: cmds.polyCylinder(n='b', sx=5, sy=1, sc=0)[0]),
                ('plane22', lambda: cmds.polyPlane(n='b', sx=2, sy=2)[0])):
    new(); c = mk()
    show(tag + '_orig', fv(c))
    cmds.polySmooth(c)
    show(tag + '_smooth', fv(c))
    cmds.polyUnsmooth(c, divisionLevels=1)
    show(tag + '_unsmooth', fv(c))
