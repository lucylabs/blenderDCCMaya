"""Edit Mesh > Extrude (polyExtrudeEdge -offset 0.1 -divisions 2 -ltz 0.5) on two border edges."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Extrude']}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]
cmds.polyExtrudeEdge(p + ".e[0]", p + ".e[2]", offset=0.1, divisions=2, localTranslateZ=0.5)
