"""Edit Mesh > Extrude options: divisions 3, thickness 1.5 (translate Y world) on a cube's top face."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="c")[0]
out_node = cmds.polyExtrudeFacet(c + ".f[1]", divisions=3, localTranslateZ=1.5, ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
