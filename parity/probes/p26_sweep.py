"""Sweep Mesh (CreateSweepMesh) on simple curves: sweepMeshCreator attribute values and the mesh points (order)."""
from mhelp import *
import maya.mel as mel
cmds.loadPlugin('sweep', quiet=True)
from p23_smartbevel import mesh
def go(tag, make, **attrs):
    new(); c = make()
    cmds.select(c); mel.eval('CreateSweepMesh')
    node = cmds.ls(type='sweepMeshCreator')[0]
    for k, v in attrs.items(): cmds.setAttr(node + '.' + k, v)
    shp = [m for m in cmds.ls(type='mesh')][0]
    a = {}
    for at in cmds.listAttr(node, k=True) or []:
        try:
            v = cmds.getAttr(node + '.' + at)
            if not isinstance(v, list): a[at] = v
        except Exception: pass
    pts, faces = mesh(shp)
    show(tag, dict(attrs=a if tag == 'circle' else {}, pts=pts, faces=faces[:12], nf=len(faces)))
go('circle', lambda: cmds.circle(nr=(0, 1, 0), r=3, n='path')[0])
go('line3', lambda: cmds.curve(d=3, p=[(0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 0, 0)], n='path'))
go('line3_4span', lambda: cmds.curve(d=3, p=[(0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0), (5, 0, 0), (6, 0, 0)], n='path'))
go('line1', lambda: cmds.curve(d=1, p=[(0, 0, 0), (4, 0, 0)], n='path'))
go('line1_2span', lambda: cmds.curve(d=1, p=[(0, 0, 0), (1, 0, 0), (4, 0, 0)], n='path'))
go('uneven3', lambda: cmds.curve(d=3, p=[(0, 0, 0), (0.2, 0, 0), (2.5, 0, 0), (3, 0, 0)], n='path'))
go('arc', lambda: cmds.curve(d=3, p=[(0, 0, 0), (1, 1, 0), (2, 1, 0), (3, 0, 0)], n='path'))
