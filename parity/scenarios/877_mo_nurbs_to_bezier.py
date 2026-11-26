"""Modify > Convert > NURBS Curve to Bezier (nurbsCurveToBezier) on a 4-CV curve."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Modify/Convert/NURBS Curve to Bezier']}

import maya.cmds as cmds

crv = cmds.curve(n="crv", d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0), (6, 1, 0)])
cmds.select(crv)
cmds.nurbsCurveToBezier()
out_type = cmds.nodeType(cmds.listRelatives(crv, shapes=True)[0])
out_cvs = cmds.getAttr(crv + ".spans")
