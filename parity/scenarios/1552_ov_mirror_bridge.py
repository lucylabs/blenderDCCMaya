"""Mesh > Mirror, Border Bridge (polyMirrorFace -mergeMode 2) on a moved half cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Mirror']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, c)
cmds.polyMirrorFace(c, axis=0, axisDirection=1, mirrorAxis=1, mergeMode=2)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
