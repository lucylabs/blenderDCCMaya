"""Sweep Mesh (mode 0) ring count of a circle's middle run [1, 7] vs precision and radius: N = floor(f(p) * length)?"""
from mhelp import *

import maya.mel as mel
cmds.loadPlugin('sweep', quiet=True)
def count(p, r):
    new(); c = cmds.circle(nr=(0, 1, 0), r=r, n='path')[0]
    cmds.select(c); mel.eval('CreateSweepMesh')
    node = cmds.ls(type='sweepMeshCreator')[0]
    cmds.setAttr(node + '.interpolationPrecision', p)
    shp = cmds.ls(type='mesh')[0]
    return cmds.polyEvaluate(shp, vertex=True) // 8
if __name__ == "__main__":
    for r in (20.0, 50.0):
        show('r%g' % r, {str(p): count(p, r) for p in (50, 60, 65, 70, 72, 75, 78, 80, 82, 85, 88, 90, 92, 94, 95, 96, 97, 98)})
    show('r_scan_p75', {str(r): count(75, r) for r in (1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 8, 10)})
