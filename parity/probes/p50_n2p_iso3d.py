"""nurbsToPoly -f 2 -ut 1 (per surf # of isoparms in 3D) on a radius-2 sphere: counts for un / vn, and the distinct
surface parameters of the output vertices (closestPoint)."""
from mhelp import *
def run(un, vn, ut=1, vt=1, r=2.0):
    new(); s = cmds.sphere(r=r, n='ball')[0]
    p = cmds.nurbsToPoly(s, f=2, pt=1, un=un, vn=vn, ut=ut, vt=vt)[0]
    pts = cmds.xform(p + '.vtx[*]', q=True, t=True, ws=True)
    f = om.MFnNurbsSurface(om.MSelectionList().add(cmds.listRelatives(s, s=True)[0]).getDagPath(0))
    us, vs = set(), set()
    for i in range(len(pts) // 3):
        _pt, u, v = f.closestPoint(om.MPoint(*pts[3 * i:3 * i + 3]))
        us.add(round(u, 4)); vs.add(round(v, 4))
    return dict(counts=cmds.polyEvaluate(p, v=True, f=True), us=sorted(us), vs=sorted(vs))
if __name__ == "__main__":
    for un, vn in ((3, 3), (1, 1), (2, 2), (4, 4), (3, 6), (6, 3), (10, 10)):
        show('ut1 %d %d' % (un, vn), run(un, vn))
    show('ut1 r5 3 3', run(3, 3, r=5.0))
    show('ut2 3 3', run(3, 3, 2, 2))
    show('ut3 3 3', run(3, 3, 3, 3))
