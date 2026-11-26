"""Edit Mesh > Flip (polyFlipEdge) on the diagonal of a triangulated 1x1 plane."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(sx=1, sy=1)[0]
cmds.polyTriangulate(plane, ch=1)
out_node = cmds.polyFlipEdge(plane + ".e[4]")
