"""Mesh Display > Soften/Harden Edges (polySoftEdge -angle 30) on a 8x6 sphere: face-corner normals."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Soften/Harden Edges'], 'dump': ['normals']}

import maya.cmds as cmds

b = cmds.polySphere(sx=8, sy=6, n="ball")[0]
cmds.polySoftEdge(b, angle=30)
