"""Edit Mesh > Extrude, Offset 0.15 (polyExtrudeFacet -offset 0.15) on the top face (inset)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Extrude']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyExtrudeFacet(c + ".f[1]", offset=0.15)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
