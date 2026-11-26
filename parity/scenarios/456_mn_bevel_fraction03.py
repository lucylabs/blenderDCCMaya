"""Edit Mesh > Bevel options: fraction 0.3 on the whole cube (all edges), segments 1."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(w=2, h=1, d=1, n="c")[0]
out_node = cmds.polyBevel3(c, fraction=0.3, offsetAsFraction=True, segments=1, ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
