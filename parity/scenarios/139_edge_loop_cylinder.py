"""Select Edge Loop (polySelect -edgeLoop) around an 8x2 cylinder (a closed loop)."""
PARITY = {"issues": [22], "tol": {}}

import maya.cmds as cmds

cyl = cmds.polyCylinder(sx=8, sy=2)[0]
out_ids = cmds.polySelect(cyl, edgeLoop=8)
out_sel = cmds.ls(sl=True, fl=True)
