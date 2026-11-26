"""Delete Edge/Vertex on the middle edge of a 2x1 plane (polyDelEdge -cv 1): one quad left."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(sx=2, sy=1)[0]
out_node = cmds.polyDelEdge(plane + ".e[3]", cleanVertices=True, ch=1)
