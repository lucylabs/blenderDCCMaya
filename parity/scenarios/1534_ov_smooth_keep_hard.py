"""Mesh > Smooth, Keep Hard Edges (polySmooth -keepHardEdge 1) on a cube with one hard edge."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Smooth']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polySoftEdge(c, angle=180)
cmds.polySoftEdge(c + ".e[0]", angle=0)
cmds.polySmooth(c, dv=1, keepHardEdge=True)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
