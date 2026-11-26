"""UV Toolkit scale: polyEditUV -pu 0.5 -pv 0.375 -su 0.5 -sv 2 on every UV of a cube."""
PARITY = {}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polyEditUV(cube + ".map[*]", pivotU=0.5, pivotV=0.375, scaleU=0.5, scaleV=2)
