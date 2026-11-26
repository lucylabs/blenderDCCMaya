"""polyListComponentConversion faces -> edges / vertices with -border (a 2x2 face block of a 4x4 plane)."""
PARITY = {"issues": [507, 456], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(w=4, h=4, sx=4, sy=4)[0]
faces = [plane + ".f[5]", plane + ".f[6]", plane + ".f[9]", plane + ".f[10]"]
out_edges_border = cmds.ls(cmds.polyListComponentConversion(faces, fromFace=True, toEdge=True, border=True), fl=True)
out_vtx_border = cmds.ls(cmds.polyListComponentConversion(faces, fromFace=True, toVertex=True, border=True), fl=True)
out_edges_internal = cmds.ls(cmds.polyListComponentConversion(faces, fromFace=True, toEdge=True, internal=True), fl=True)
