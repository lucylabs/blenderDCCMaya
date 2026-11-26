"""Select Edge Ring (polySelect -edgeRing) on a side edge of an 8x2 cylinder."""
PARITY = {"issues": [22], "tol": {}}

import maya.cmds as cmds

cyl = cmds.polyCylinder(sx=8, sy=2)[0]
out_ids = cmds.polySelect(cyl, edgeRing=16)
out_sel = cmds.ls(sl=True, fl=True)
