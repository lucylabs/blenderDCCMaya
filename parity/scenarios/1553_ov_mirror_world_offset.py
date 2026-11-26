"""Mesh > Mirror, World axis at X = 2 (polyMirrorFace -mirrorAxis 2 -mirrorPosition 2) of a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Mirror']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyMirrorFace(c, axis=0, axisDirection=1, mirrorAxis=2, mirrorPosition=2, mergeMode=0)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
