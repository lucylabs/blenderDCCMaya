"""Mesh Tools > Insert Edge Loop (polySplitRing -weight 0.25) on a cube edge ring."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Tools/Insert Edge Loop']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polySplitRing(b + ".e[0]", splitType=1, weight=0.25, smoothingAngle=30)
