"""Edit Mesh > Bevel options: segments 3 (fraction 0.5 default) on one cube edge."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="c")[0]
out_node = cmds.polyBevel3(c + ".e[0]", fraction=0.5, offsetAsFraction=True, segments=3, ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
