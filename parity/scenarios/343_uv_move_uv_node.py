"""polyMoveUV -tu 0.25 -tv -0.1 -rx 0 -ra 15 -pvu 0.5 -pvv 0.5 on a cube's side faces."""
PARITY = {}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polyMoveUV(cube + ".f[2:3]", translateU=0.25, translateV=-0.1, rotationAngle=15, pivotU=0.5, pivotV=0.5)
