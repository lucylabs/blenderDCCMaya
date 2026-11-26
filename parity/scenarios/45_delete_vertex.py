"""Delete Edge/Vertex: polyDelEdge without cleaning vertices on the middle edge of a 2x1 plane, then polyDelVertex on the two left-over valence-2 vertices."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(sx=2, sy=1)[0]
cmds.polyDelEdge(plane + ".e[3]", cleanVertices=False, ch=1)
out_mid = cmds.polyEvaluate(plane, vertex=True)
out_node = cmds.polyDelVertex(plane + ".vtx[1]", plane + ".vtx[4]", ch=1)
out_after = cmds.polyEvaluate(plane, vertex=True)
