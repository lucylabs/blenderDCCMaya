"""Create > Curve Tools > EP Curve Tool result (curve -editPoint, degree 3) through four points."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Create/Curve Tools/EP Curve Tool']}

import maya.cmds as cmds

out_crv = cmds.curve(d=3, ep=[(0, 0, 0), (2, 2, 0), (4, 0, 0), (6, 2, 0)])
