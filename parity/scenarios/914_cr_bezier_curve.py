"""Create > Curve Tools > Bezier Curve Tool result (curve -bezier) with two segments."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Create/Curve Tools/Bezier Curve Tool']}

import maya.cmds as cmds

out_crv = cmds.curve(bezier=True, d=3, p=[(0, 0, 0), (1, 2, 0), (2, 2, 0), (3, 0, 0), (4, -2, 0), (5, -2, 0), (6, 0, 0)])
out_type = cmds.nodeType(cmds.listRelatives(out_crv, shapes=True)[0])
out_cvs = [cmds.pointPosition(out_crv + ".cv[%d]" % i) for i in range(7)]
