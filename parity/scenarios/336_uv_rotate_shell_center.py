"""UV Toolkit Rotate -90 about the shell centre: polyEvaluate -bc2 of the top face's UVs, then polyEditUV -a -90."""
PARITY = {}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
uvs = cmds.polyListComponentConversion(cube + ".f[1]", toUV=True)
out_bb = cmds.polyEvaluate(uvs, boundingBoxComponent2d=True)
(u0, u1), (v0, v1) = out_bb
cmds.polyEditUV(uvs, pivotU=(u0 + u1) / 2, pivotV=(v0 + v1) / 2, angle=-90)
