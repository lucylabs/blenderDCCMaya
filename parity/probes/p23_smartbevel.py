"""PolySmartBevel on cube edges: node attributes, output vertices (order), faces; scale / edge variations."""
from mhelp import *
import maya.mel as mel
def mesh(name):
    f = om.MFnMesh(om.MSelectionList().add(name).getDagPath(0))
    pts = [tuple(round(c, 6) for c in (p.x, p.y, p.z)) for p in f.getPoints()]
    faces = [list(f.getPolygonVertices(i)) for i in range(f.numPolygons)]
    return pts, faces
def go(tag, make, edges):
    new(); c = make()
    cmds.select([c + '.e[%d]' % e for e in edges])
    mel.eval('PolySmartBevel')
    sel = cmds.ls(sl=True)
    node = cmds.ls(type='polySmartBevel') or cmds.ls(type='polyBevel3')
    attrs = {}
    for n in node:
        for a in cmds.listAttr(n, k=True) or []:
            try: attrs[a] = cmds.getAttr(n + '.' + a)
            except Exception: pass
        for a in ('offset', 'fraction', 'offsetAsFraction', 'segments', 'depth', 'chamfer', 'mitering', 'smoothingAngle', 'autoFit', 'roundness'):
            try: attrs[a] = cmds.getAttr(n + '.' + a)
            except Exception: pass
    pts, faces = mesh(c)
    show(tag, dict(sel=sel, nodes=node, types=[cmds.nodeType(n) for n in node], attrs=attrs, pts=pts, faces=faces, hist=cmds.listHistory(c)))
if __name__ == "__main__": go('cube_e0', lambda: cmds.polyCube(n='box')[0], [0])
if __name__ == "__main__": go('cube2_e0', lambda: cmds.polyCube(n='box', w=2, h=2, d=2)[0], [0])
if __name__ == "__main__": go('cube_wide_e0', lambda: cmds.polyCube(n='box', w=4)[0], [0])
if __name__ == "__main__": go('cube_e4', lambda: cmds.polyCube(n='box')[0], [4])
if __name__ == "__main__": go('cube_e0_e1', lambda: cmds.polyCube(n='box')[0], [0, 1])
if __name__ == "__main__": go('cube_tall_e4', lambda: cmds.polyCube(n='box', h=3)[0], [4])
