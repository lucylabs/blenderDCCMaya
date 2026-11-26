"""Edit Mesh > Merge with threshold 0 on a combined pair of touching cubes: only coincident vertices merge."""
PARITY = {'limit': "BMesh can't hold duplicate faces", "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(1, 0, 0, b)
m = cmds.polyUnite(a, b, ch=1)[0]
out_node = cmds.polyMergeVertex(m + ".vtx[*]", distance=0.0, ch=1)
out_counts = cmds.polyEvaluate(m, vertex=True, face=True)
