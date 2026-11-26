"""polyListComponentConversion vertices -> faces, default (touching) and -internal (contained), on a 3x3 plane."""
PARITY = {"issues": [507], "tol": {}}

import maya.cmds as cmds

plane = cmds.polyPlane(w=3, h=3, sx=3, sy=3)[0]
verts = [plane + ".vtx[0]", plane + ".vtx[1]", plane + ".vtx[4]", plane + ".vtx[5]", plane + ".vtx[6]"]
out_faces = cmds.ls(cmds.polyListComponentConversion(verts, fromVertex=True, toFace=True), fl=True)
out_faces_internal = cmds.ls(cmds.polyListComponentConversion(verts, fromVertex=True, toFace=True, internal=True), fl=True)
