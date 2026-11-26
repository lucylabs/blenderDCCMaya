"""polySelect -edgeLoop and -edgeLoopOrBorder on a border edge of a 3x3 plane (loop stops at corners?)."""
PARITY = {"issues": [456], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(w=3, h=3, sx=3, sy=3)[0]
out_loop = cmds.polySelect(plane, edgeLoop=0)
out_loop_or_border = cmds.polySelect(plane, edgeLoopOrBorder=0)
out_sel = cmds.ls(sl=True, fl=True)
