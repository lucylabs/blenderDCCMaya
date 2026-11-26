"""Edit Mesh > Extrude on one border edge of a 1x1 plane (polyExtrudeEdge, translateY 1)."""
PARITY = {"issues": [321], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(sx=1, sy=1, w=2, h=2)[0]
out_node = cmds.polyExtrudeEdge(plane + ".e[0]", constructionHistory=True, keepFacesTogether=True, divisions=1,
                                twist=0, taper=1, offset=0, thickness=0, smoothingAngle=30, translateY=1)
