"""Select Edge Loop (polySelect -edgeLoop) on an inner edge of a 4x4 plane: ids and selection."""
PARITY = {"issues": [22, 84], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(w=4, h=4, sx=4, sy=4)[0]
out_ids = cmds.polySelect(plane, edgeLoop=12)
out_sel = cmds.ls(sl=True, fl=True)
