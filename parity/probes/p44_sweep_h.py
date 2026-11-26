"""Sweep Mesh precision mode: spacing h(p) = L / n to ~1e-4 relative on a long straight line (n ~ 10000), p = 0..100 and some fractions."""
from mhelp import *
import json
import maya.mel as mel
cmds.loadPlugin('sweep', quiet=True)
new(); c = cmds.curve(d=1, p=[(0, 0, 0), (1, 0, 0)], n='path')
cmds.select(c); mel.eval('CreateSweepMesh')
node = cmds.ls(type='sweepMeshCreator')[0]; shp = cmds.ls(type='mesh')[0]
def n(L, p):
    cmds.setAttr(node + '.interpolationPrecision', p)
    cmds.setAttr(c + '.cv[1]', L, 0, 0)
    return cmds.polyEvaluate(shp, vertex=True) // 8 - 1
if __name__ == "__main__":
    est = json.loads(open('p43_sweep_line.out').read().split('L1000 ')[1].split('\n')[0])
    out = {}
    for p in list(range(0, 101)) + [74.5, 75.5, 12.5, 87.5]:
        e = 1000.0 / est[str(int(p))] if str(p) in est else 1000.0 / est[str(int(p))]
        L = 10000 * e
        k = n(L, p)
        out[str(p)] = [L, k, L / k]
    show('h', out)
