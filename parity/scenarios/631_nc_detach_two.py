"""detachCurve at two parameters (u=0.5 and u=1.5): three pieces."""
PARITY = {"issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
out_nodes = cmds.detachCurve(crv + '.u[0.5]', crv + '.u[1.5]', rpo=True)
