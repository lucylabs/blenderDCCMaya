"""Edit Mesh > Flip (polyFlipEdge) of a triangulated plane's diagonal."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Flip']}

import maya.cmds as cmds

p = cmds.polyPlane(w=2, h=2, sx=1, sy=1, n="pl")[0]
cmds.polyTriangulate(p)
cmds.polyFlipEdge(p + ".e[4]")
