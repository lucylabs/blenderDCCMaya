"""Mesh Tools > Make Hole (polyMergeFacet, default merge mode) of a small face into a big face of one mesh."""
PARITY = {'limit': 'Blender has no faces with holes', 'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Mesh Tools/Make Hole']}

import maya.cmds as cmds

a = cmds.polyPlane(n="big", w=4, h=4, sx=1, sy=1)[0]
b = cmds.polyPlane(n="small", w=1, h=1, sx=1, sy=1)[0]
cmds.move(0, 0.5, 0, b)
m = cmds.polyUnite(a, b, ch=False, n="m")[0]
out_node = cmds.polyMergeFacet(m, firstFacet=0, secondFacet=1)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
