"""Sweep Mesh precision rings: Maya keeps the uniform-parameter guess when its arc-length error is under a tolerance, else
solves for the arc-length position. Find the tolerance: circle s8 radius r, precision chosen so run [0,1] gets 4 rings;
report |arcLen(0.25) - L/4| and whether ring 1 moved off 0.25."""
from mhelp import *
import maya.mel as mel
cmds.loadPlugin('sweep', quiet=True)
A, B, C = -114.52083333333333, 324.9375, -310.40666666666667
def p_for(h):
    lo, hi = 0.0, 100.0
    for _ in range(60):
        m = (lo + hi) / 2; x = m / 100
        if ((A * x + B) * x + C) * x + 100 > h: lo = m
        else: hi = m
    return lo
def test(r):
    new(); c = cmds.circle(nr=(0, 1, 0), r=r, s=8, n='path')[0]
    cmds.select(c); mel.eval('CreateSweepMesh')
    node = cmds.ls(type='sweepMeshCreator')[0]
    f = fn(cmds.listRelatives(c, s=True)[0])
    L = f.findLengthFromParam(1.0)
    cmds.setAttr(node + '.interpolationPrecision', p_for(L / 4.5))
    shp = cmds.ls(type='mesh')[0]
    pts = cmds.xform(shp + '.vtx[8:15]', q=True, t=True, ws=True)
    q = [sum(pts[3 * i + a] for i in range(8)) / 8 for a in range(3)]
    t = f.closestPoint(om.MPoint(*q))[1]
    return dict(r=r, n=cmds.polyEvaluate(shp, v=True) // 8, t=round(t, 7), err=f.findLengthFromParam(0.25) - L / 4)
if __name__ == "__main__":
    for r in (3, 4, 4.5, 5, 5.2, 5.4, 5.6, 5.8, 6, 6.5, 7, 8):
        show('r', test(r))
