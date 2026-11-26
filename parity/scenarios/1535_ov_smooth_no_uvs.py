"""Mesh > Smooth, Smooth UVs off (polySmooth -smoothUVs 0) on a cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Mesh/Smooth']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polySmooth(c, dv=1, smoothUVs=False)
out_counts = cmds.polyEvaluate(c, v=True, f=True, uvcoord=True)
