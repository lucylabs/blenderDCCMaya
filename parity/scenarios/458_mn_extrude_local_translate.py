"""Edit Mesh > Extrude options: local translate Z 1 and local scale 0.5 on a sphere's two faces (kept together)."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.polySphere(sx=8, sy=6, n="s")[0]
out_node = cmds.polyExtrudeFacet(s + ".f[20:21]", keepFacesTogether=True, localTranslateZ=1, localScale=(0.5, 0.5, 0.5),
                                 ch=1)
out_counts = cmds.polyEvaluate(s, vertex=True, face=True)
