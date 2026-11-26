"""UV Toolkit rotate: polyEditUV -pu 0.5 -pv 0.5 -a 30 on the UVs of the cube's front face."""
PARITY = {}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
uvs = cmds.polyListComponentConversion(cube + ".f[0]", toUV=True)
cmds.polyEditUV(uvs, pivotU=0.5, pivotV=0.5, angle=30)
