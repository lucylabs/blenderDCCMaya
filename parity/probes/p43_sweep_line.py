"""Sweep Mesh precision mode on a straight 1-span line of length L: segment count n(L, p) -> spacing h(p)."""
from mhelp import *
import maya.mel as mel
cmds.loadPlugin('sweep', quiet=True)
new(); c = cmds.curve(d=3, p=[(0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 0, 0)], n='path')
cmds.select(c); mel.eval('CreateSweepMesh')
node = cmds.ls(type='sweepMeshCreator')[0]; shp = cmds.ls(type='mesh')[0]
def n(L, p):
    cmds.setAttr(node + '.interpolationPrecision', p)
    cmds.xform(c, s=(L / 3.0, 1, 1))
    for i in range(4): cmds.setAttr(c + '.cv[%d]' % i, L * i / 3.0, 0, 0)
    cmds.xform(c, s=(1, 1, 1))
    return cmds.polyEvaluate(shp, vertex=True) // 8 - 1
if __name__ == "__main__":
    show('L1000', {p: n(1000.0, p) for p in range(0, 101, 1)})
    show('L1', {p: n(1.0, p) for p in range(0, 101, 5)})
    # threshold of n at p75 near small L
    show('p75', {round(L, 3): n(L, 75) for L in [0.5 + 0.05 * i for i in range(120)]})
