"""Sweep Mesh (default Precision mode) ring centres along a circle: where do the rings sit (angle) for a given precision and radius?"""
from mhelp import *
import math
import maya.mel as mel
cmds.loadPlugin('sweep', quiet=True)
def rings(p, r, sections=8, open_=False):
    new()
    if open_:
        c = cmds.circle(nr=(0, 1, 0), r=r, s=sections, n='path')[0]
    else:
        c = cmds.circle(nr=(0, 1, 0), r=r, s=sections, n='path')[0]
    cmds.select(c); mel.eval('CreateSweepMesh')
    node = cmds.ls(type='sweepMeshCreator')[0]
    if p is not None:
        cmds.setAttr(node + '.interpolationPrecision', p)
    shp = cmds.ls(type='mesh')[0]
    pts = cmds.xform(shp + '.vtx[*]', q=True, t=True, ws=True)
    n = len(pts) // 3
    P = [pts[3 * i:3 * i + 3] for i in range(n)]
    out = []
    k = n // 8
    for j in range(k):
        ring = P[j * 8:(j + 1) * 8]
        cx = sum(q[0] for q in ring) / 8; cz = sum(q[2] for q in ring) / 8
        out.append(round(math.degrees(math.atan2(cz, cx)), 4))
    return dict(n=n, mode=cmds.getAttr(node + '.interpolationMode'), prec=cmds.getAttr(node + '.interpolationPrecision'),
                ang=out, first=[[round(x, 4) for x in q] for q in P[:8]])
if __name__ == "__main__":
    show('r3', rings(None, 3))
    show('r20p50', rings(50, 20))
    show('r3s4', rings(None, 3, sections=4))
    show('r3s16', rings(None, 3, sections=16))
