"""Edit Mesh > Collapse (polyCollapseEdge) of two cube edges."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Collapse']}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]
cmds.polyCollapseEdge(p + ".e[5]", p + ".e[14]")
out_v = cmds.polyEvaluate(p, v=True)
