"""Sweep Mesh (mode 0 = precision) ring parameters on the path (closestPoint of each ring centre) for circles and open curves."""
from mhelp import *
import maya.mel as mel
cmds.loadPlugin('sweep', quiet=True)
def params(make, p=None, steps=None, mode=None):
    new(); c = make()
    cmds.select(c); mel.eval('CreateSweepMesh')
    node = cmds.ls(type='sweepMeshCreator')[0]
    if mode is not None: cmds.setAttr(node + '.interpolationMode', mode)
    if p is not None: cmds.setAttr(node + '.interpolationPrecision', p)
    if steps is not None: cmds.setAttr(node + '.interpolationSteps', steps)
    shp = cmds.ls(type='mesh')[0]
    pts = cmds.xform(shp + '.vtx[*]', q=True, t=True, ws=True)
    n = len(pts) // 3
    f = fn(cmds.listRelatives(c, s=True)[0])
    out = []
    for j in range(n // 8):
        q = [sum(pts[3 * (j * 8 + i) + a] for i in range(8)) / 8 for a in range(3)]
        out.append(round(f.closestPoint(om.MPoint(*q))[1], 4))
    return out
circ = lambda s, r: (lambda: cmds.circle(nr=(0, 1, 0), r=r, s=s, n='path')[0])
line = lambda pts, d=3: (lambda: cmds.curve(d=d, ep=pts, n='path'))
if __name__ == "__main__":
    print(cmds.attributeQuery('interpolationMode', type='sweepMeshCreator', le=True) if hasattr(cmds, 'attributeQuery') else '')
    for s, r in ((8, 3), (8, 1), (8, 10), (6, 3), (12, 3), (5, 3)):
        show('circ s%d r%g' % (s, r), params(circ(s, r)))
    show('line5', params(line([(0, 0, 0), (2, 0, 0), (4, 0, 0), (6, 0, 0), (8, 0, 0), (10, 0, 0)])))
    show('arc_ep', params(line([(0, 0, 0), (2, 1, 0), (4, 0, 0), (6, -1, 0), (8, 0, 0), (10, 2, 0)])))
    show('arc_ep_d1', params(line([(0, 0, 0), (2, 1, 0), (4, 0, 0), (6, -1, 0), (8, 0, 0), (10, 2, 0)], 1)))
    for p in (0, 25, 50, 90):
        show('circ s8 r3 p%g' % p, params(circ(8, 3), p=p))
    for m in (1, 2, 3):
        show('circ s8 r3 mode%d' % m, params(circ(8, 3), mode=m))
