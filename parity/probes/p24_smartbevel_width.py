"""PolySmartBevel automatic width vs the mesh: cube dimensions, subdivisions, edge sets, other primitives."""
from mhelp import *
import maya.mel as mel
def width(make, edges):
    new(); c = make()
    cmds.select([c + '.e[%d]' % e for e in edges])
    mel.eval('PolySmartBevel')
    n = cmds.ls(type='polySmartBevel')
    return round(cmds.getAttr(n[0] + '.width'), 9) if n else None
rows = []
for w, h, d in ((1, 1, 1), (1, 3, 1), (1, 1, 3), (1, 3, 3), (2, 1, 1), (1, 0.5, 1), (1, 1, 0.5), (1, 0.5, 0.5), (0.5, 0.5, 0.5), (10, 10, 10), (1, 2, 1)):
    rows.append(('cube w%g h%g d%g e0' % (w, h, d), width(lambda: cmds.polyCube(w=w, h=h, d=d, n='b')[0], [0])))
for sx in (2, 3):
    rows.append(('cube sx%d e0' % sx, width(lambda: cmds.polyCube(sx=sx, n='b')[0], [0])))
    rows.append(('cube sy%d e0' % sx, width(lambda: cmds.polyCube(sy=sx, n='b')[0], [0])))
for es in ([0, 1], [0, 2], [0, 4], [0, 1, 2, 3], list(range(12)), [0, 5], [0, 6]):
    rows.append(('cube e%s' % es, width(lambda: cmds.polyCube(n='b')[0], es)))
rows.append(('plane e0', width(lambda: cmds.polyPlane(sx=1, sy=1, n='b')[0], [0])))
rows.append(('cyl e0', width(lambda: cmds.polyCylinder(n='b')[0], [0])))
rows.append(('cyl e20', width(lambda: cmds.polyCylinder(n='b')[0], [20])))
rows.append(('cyl e40', width(lambda: cmds.polyCylinder(n='b')[0], [40])))
rows.append(('cube moved e0', width(lambda: cmds.move(5, 0, 0, cmds.polyCube(n='b')[0]) or 'b', [0])))
rows.append(('cube scaled2 e0', width(lambda: cmds.scale(2, 2, 2, cmds.polyCube(n='b')[0]) or 'b', [0])))
for r in rows: print('row', r[0], '|', r[1])
