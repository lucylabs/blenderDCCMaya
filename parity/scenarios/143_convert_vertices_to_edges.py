"""polyListComponentConversion vertices -> edges, default and -internal, on a 3x3 plane."""
PARITY = {"issues": [507], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(w=3, h=3, sx=3, sy=3)[0]
verts = [plane + ".vtx[5]", plane + ".vtx[6]", plane + ".vtx[9]", plane + ".vtx[10]"]
out_edges = cmds.ls(cmds.polyListComponentConversion(verts, fromVertex=True, toEdge=True), fl=True)
out_edges_internal = cmds.ls(cmds.polyListComponentConversion(verts, fromVertex=True, toEdge=True, internal=True), fl=True)
