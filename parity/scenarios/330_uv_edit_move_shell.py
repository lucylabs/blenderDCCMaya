"""UV Toolkit move: polyEditUV -u 0.1 -v 0.2 (relative) on the UVs of one face shell (cube top face)."""
PARITY = {}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
uvs = cmds.polyListComponentConversion(cube + ".f[1]", toUV=True)
cmds.polyEditUV(uvs, u=0.1, v=0.2)
