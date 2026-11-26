"""Mesh Tools > Insert Edge Loop (Multiple edge loops: polySplitRing -splitType 2 -divisions 3)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Tools/Insert Edge Loop']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polySplitRing(b + ".e[0]", splitType=2, divisions=3)
