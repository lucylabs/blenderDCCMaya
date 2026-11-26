"""Edit Mesh > Extrude, Thickness 0.4 (polyExtrudeFacet -thickness 0.4) on the top face."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Extrude']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyExtrudeFacet(c + ".f[1]", thickness=0.4)
out_counts = cmds.polyEvaluate(c, v=True, f=True)
