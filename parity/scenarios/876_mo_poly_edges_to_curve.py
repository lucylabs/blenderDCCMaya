"""Modify > Convert > Polygon Edges to Curve (polyToCurve -form 2 -degree 3) on a cylinder's cap ring."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Modify/Convert/Polygon Edges to Curve']}

import maya.cmds as cmds

c = cmds.polyCylinder(n="cyl", sx=8)[0]
out_crv = cmds.polyToCurve(c + ".e[0:7]", form=2, degree=3, conformToSmoothMeshPreview=1)
