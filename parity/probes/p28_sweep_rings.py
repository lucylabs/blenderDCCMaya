"""Sweep Mesh ring placement: interpolation attributes, ring centres -> curve parameters, vs precision / steps."""
from mhelp import *
import maya.mel as mel
cmds.loadPlugin('sweep', quiet=True)
from p23_smartbevel import mesh
def rings(tag, make, sides=8, **attrs):
    new(); c = make()
    cmds.select(c); mel.eval('CreateSweepMesh')
    node = cmds.ls(type='sweepMeshCreator')[0]
    for k, v in attrs.items(): cmds.setAttr(node + '.' + k, v)
    shp = cmds.ls(type='mesh')[0]
    pts, faces = mesh(shp)
    fc = om.MFnNurbsCurve(om.MSelectionList().add(c).getDagPath(0))
    out = []
    for r in range(len(pts) // sides):
        ring = pts[r * sides:(r + 1) * sides]
        ctr = om.MPoint(*[sum(p[i] for p in ring) / sides for i in range(3)])
        cp, u = fc.closestPoint(ctr, space=om.MSpace.kWorld)
        out.append(round(u, 6))
    info = {a: cmds.getAttr(node + '.' + a) for a in cmds.listAttr(node) if a.startswith('interpolation')}
    show(tag, dict(u=out, info=info, knots=[round(k, 4) for k in fc.knots()], nrings=len(out)))
circle = lambda: cmds.circle(nr=(0, 1, 0), r=3, n='path')[0]
rings('circle', circle)
for p in (0, 10, 25, 50, 60, 70, 80, 90, 95, 100):
    rings('circle_p%d' % p, circle, interpolationPrecision=p)
line4 = lambda: cmds.curve(d=3, p=[(0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0), (5, 0, 0), (6, 0, 0)], n='path')
rings('line4', line4)
rings('wavy', lambda: cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (2, -2, 0), (3, 2, 0), (4, -2, 0), (5, 2, 0), (6, 0, 0)], n='path'))
rings('circle_s4', lambda: cmds.circle(nr=(0, 1, 0), r=3, n='path', s=4)[0])
rings('circle_s16', lambda: cmds.circle(nr=(0, 1, 0), r=3, n='path', s=16)[0])
rings('circle_r1', lambda: cmds.circle(nr=(0, 1, 0), r=1, n='path')[0])
rings('circle_r10', lambda: cmds.circle(nr=(0, 1, 0), r=10, n='path')[0])
for m in range(4):
    rings('circle_mode%d' % m, circle, interpolationMode=m)
