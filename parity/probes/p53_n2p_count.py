"""nurbsToPoly -f 0 -pt 0 -pc N (count, triangles) and -f 1 (standard fit, chord height) on a radius-2 sphere: the
distinct (u, v) of the output vertices, vertex order (first 12 as (u, v)) and the first faces."""
from mhelp import *
def run(**kw):
    new(); s = cmds.sphere(r=2, n='ball')[0]
    p = cmds.nurbsToPoly(s, **kw)[0]
    pts = cmds.xform(p + '.vtx[*]', q=True, t=True, ws=True)
    f = om.MFnNurbsSurface(om.MSelectionList().add(cmds.listRelatives(s, s=True)[0]).getDagPath(0))
    uv = []
    for i in range(len(pts) // 3):
        _pt, u, v = f.closestPoint(om.MPoint(*pts[3 * i:3 * i + 3]))
        uv.append((round(u, 4), round(v, 4)))
    faces = [cmds.polyInfo(p + '.f[%d]' % i, fv=True)[0].split()[2:] for i in range(6)]
    return dict(counts=cmds.polyEvaluate(p, v=True, f=True), us=sorted({a for a, b in uv}), vs=sorted({b for a, b in uv}),
                first=uv[:14], faces=faces)
if __name__ == "__main__":
    show('pc200', run(f=0, pt=0, pc=200))
    show('pc100', run(f=0, pt=0, pc=100))
    show('pc200q', run(f=0, pt=1, pc=200))
    show('std', run(f=1, pt=1, cht=0.1, chr=0.9, ft=0.01, mel=0.001, d=0.1, ucr=False))
