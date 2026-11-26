"""Mesh > Quadrangulate a triangulated 2x2 plane (polyQuad, angle 30)."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(sx=2, sy=2)[0]
cmds.polyTriangulate(plane, ch=1)
out_node = cmds.polyQuad(plane, angle=30, keepGroupBorder=True, keepTextureBorders=True, keepHardEdges=True, ch=1)
