"""Edit Mesh > Delete Edge/Vertex (polyDelEdge -cleanVertices 1) on a plane's inner edge loop."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Delete Edge/Vertex']}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]
cmds.polyDelEdge(p + ".e[1]", p + ".e[10]", p + ".e[19]", p + ".e[28]", cleanVertices=True)
out_v = cmds.polyEvaluate(p, v=True)
