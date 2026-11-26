"""polyExtrudeEdge on two border edges of a plane, localTranslateZ 1 (along the face normal side), 2 divisions."""
PARITY = {"issues": [321], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(sx=2, sy=1, w=2, h=1)[0]
out_node = cmds.polyExtrudeEdge(plane + ".e[0]", plane + ".e[2]", keepFacesTogether=True, divisions=2, localTranslateZ=1)
