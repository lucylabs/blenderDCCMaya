"""Edit Mesh > Extrude (polyExtrudeEdge -localTranslateZ 1) on a plane border edge."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Extrude']}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]
cmds.polyExtrudeEdge(p + ".e[0]", localTranslateZ=1)
