"""UV Layout: polyLayoutUV -l 1 -sc 2 -se 2 (along U, stretch to square, separate all) on a cylinder."""
PARITY = {'tol': {'uv': 0.001}}

import maya.cmds as cmds

cyl = cmds.polyCylinder(sx=6, sy=1)[0]
cmds.polyLayoutUV(cyl + ".f[*]", layout=1, scale=2, separate=2, percentageSpace=2)
