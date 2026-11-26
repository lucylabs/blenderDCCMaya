"""Sweep Mesh precision rings: exact ring parameters (7 digits) and the arc length there (MFnNurbsCurve.findLengthFromParam), to see how Maya spaces rings inside a run."""
from mhelp import *
import maya.mel as mel
cmds.loadPlugin('sweep', quiet=True)
def rings(s, r, p=75.0):
    new(); c = cmds.circle(nr=(0, 1, 0), r=r, s=s, n='path')[0]
    cmds.select(c); mel.eval('CreateSweepMesh')
    node = cmds.ls(type='sweepMeshCreator')[0]
    cmds.setAttr(node + '.interpolationPrecision', p)
    shp = cmds.ls(type='mesh')[0]
    pts = cmds.xform(shp + '.vtx[*]', q=True, t=True, ws=True)
    f = fn(cmds.listRelatives(c, s=True)[0])
    out = []
    for j in range(len(pts) // 24):
        q = [sum(pts[3 * (j * 8 + i) + a] for i in range(8)) / 8 for a in range(3)]
        t = f.closestPoint(om.MPoint(*q))[1]
        out.append((round(t, 7), round(f.findLengthFromParam(t), 7)))
    return out
if __name__ == "__main__":
    show('s8r3', rings(8, 3))
    show('s8r10', rings(8, 10))
    show('s8r3p90', rings(8, 3, 90.0))
