"""Edit Mesh > Extrude options: keep faces together off, on the top and front faces of a cube (localTranslateZ 0.5)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="c")[0]
out_node = cmds.polyExtrudeFacet(c + ".f[0:1]", keepFacesTogether=False, localTranslateZ=0.5, ch=1)
out_counts = cmds.polyEvaluate(c, vertex=True, face=True)
