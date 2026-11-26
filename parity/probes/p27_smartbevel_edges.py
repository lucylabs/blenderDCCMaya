"""PolySmartBevel single edge: edge vertex pairs (ids) for cube e0 / e4 / e9, and a subdivided cube edge."""
from mhelp import *
import maya.mel as mel
from p23_smartbevel import mesh
def edges(name):
    f = om.MFnMesh(om.MSelectionList().add(name).getDagPath(0))
    return [list(f.getEdgeVertices(i)) for i in range(f.numEdges)]
for tag, make, e in (('e0', lambda: cmds.polyCube(n='box')[0], 0), ('e4', lambda: cmds.polyCube(n='box')[0], 4),
                     ('e9', lambda: cmds.polyCube(n='box')[0], 9), ('e7', lambda: cmds.polyCube(n='box')[0], 7),
                     ('sx2_e0', lambda: cmds.polyCube(n='box', sx=2)[0], 0)):
    new(); c = make()
    before = edges(c)
    cmds.select(c + '.e[%d]' % e); mel.eval('PolySmartBevel')
    pts, faces = mesh(c)
    show(tag, dict(before=before, edges=edges(c), pts=pts, faces=faces, w=cmds.getAttr('polySmartBevel1.width')))
