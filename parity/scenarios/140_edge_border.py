"""Select Border Edge (polySelect -edgeBorder) from one border edge of a 3x3 plane."""
PARITY = {"issues": [456], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(w=3, h=3, sx=3, sy=3)[0]
out_ids = cmds.polySelect(plane, edgeBorder=0)
out_sel = cmds.ls(sl=True, fl=True)
