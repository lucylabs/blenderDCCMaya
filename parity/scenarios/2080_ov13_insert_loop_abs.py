"""Mesh Tools > Insert Edge Loop (absolute distance: polySplitRing -splitType 0 -weight 0.2 -direction 1)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Tools/Insert Edge Loop']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polySplitRing(b + ".e[0]", splitType=0, weight=0.2, direction=1)
