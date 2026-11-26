"""Mesh Display > Soften/Harden Edges (polySoftEdge -angle 30) on a 20-sided cylinder."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['normals'], 'menu': ['Mesh Display/Soften/Harden Edges']}

import maya.cmds as cmds

c = cmds.polyCylinder(n="cyl", sx=20)[0]
out_node = cmds.polySoftEdge(c, angle=30)
