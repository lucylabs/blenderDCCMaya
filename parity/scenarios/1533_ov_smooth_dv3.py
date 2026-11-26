"""Mesh > Smooth, Divisions 3 (polySmooth -dv 3) on a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Smooth']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polySmooth(c, dv=3)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
