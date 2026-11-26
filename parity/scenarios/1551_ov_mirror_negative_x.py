"""Mesh > Mirror, Direction negative (polyMirrorFace -axis 0 -axisDirection 0) on a moved cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Mirror']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.move(1, 0, 0, c)
cmds.polyMirrorFace(c, axis=0, axisDirection=0, mirrorAxis=1, mergeMode=1)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
