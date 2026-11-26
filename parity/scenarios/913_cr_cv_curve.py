"""Create > Curve Tools > CV Curve Tool result (curve -point, degree 3) with five CVs."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Create/Curve Tools/CV Curve Tool']}

import maya.cmds as cmds

out_crv = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 1), (4, 0, 0), (6, 1, 0)])
