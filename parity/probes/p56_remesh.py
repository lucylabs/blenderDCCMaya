"""polyRemesh (defaults): node defaults; counts and edge-length histograms on cubes of several sizes / divisions, a
plane, a sphere; maxEdgeLength / refineThreshold variants."""
from mhelp import *
import collections
def stats(s):
    f = om.MFnMesh(om.MSelectionList().add(s).getDagPath(0))
    pts = f.getPoints()
    ls = [round((pts[a] - pts[b]).length(), 3) for a, b in (f.getEdgeVertices(i) for i in range(f.numEdges))]
    return dict(v=f.numVertices, e=f.numEdges, f=f.numPolygons, hist=sorted(collections.Counter(ls).items()),
                bbox=[round(x, 4) for x in cmds.exactWorldBoundingBox(s)])
def run(tag, mk, **kw):
    new(); c = mk()
    before = stats(c)
    n = cmds.polyRemesh(c, **kw)[0]
    show(tag, dict(before=dict(v=before['v'], f=before['f'], hist=before['hist']), after=stats(c)))
    return n
n = run('cube2', lambda: cmds.polyCube(w=2, h=2, d=2, n='c')[0])
show('defaults', {a: cmds.getAttr(n + '.' + a) for a in cmds.listAttr(n, k=True) or [] if not isinstance(cmds.getAttr(n + '.' + a), list)})
run('cube1', lambda: cmds.polyCube(w=1, h=1, d=1, n='c')[0])
run('cube4', lambda: cmds.polyCube(w=4, h=4, d=4, n='c')[0])
run('cube2_s2', lambda: cmds.polyCube(w=2, h=2, d=2, sx=2, sy=2, sz=2, n='c')[0])
run('box_421', lambda: cmds.polyCube(w=4, h=2, d=1, n='c')[0])
run('plane', lambda: cmds.polyPlane(w=2, h=2, sx=1, sy=1, n='c')[0])
run('plane_s4', lambda: cmds.polyPlane(w=2, h=2, sx=4, sy=4, n='c')[0])
run('sphere', lambda: cmds.polySphere(r=1, sx=8, sy=6, n='c')[0])
run('cube2_mel1', lambda: cmds.polyCube(w=2, h=2, d=2, n='c')[0], maxEdgeLength=1.0)
run('cube2_rft2', lambda: cmds.polyCube(w=2, h=2, d=2, n='c')[0], refineThreshold=2.0)
run('cube2_rft05', lambda: cmds.polyCube(w=2, h=2, d=2, n='c')[0], refineThreshold=0.5)
