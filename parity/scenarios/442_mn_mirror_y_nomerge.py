"""Mesh > Mirror across world Y, no merge (mergeMode 0), on a cube moved up 1."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="c")[0]
cmds.move(0, 1, 0, c)
out_node = cmds.polyMirrorFace(c, ws=True, cutMesh=0, axis=1, axisDirection=1, mergeMode=0, mirrorAxis=2,
                               mirrorPosition=0, ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
