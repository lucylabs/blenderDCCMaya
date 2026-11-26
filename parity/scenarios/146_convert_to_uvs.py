"""Convert Selection > To UVs (polyListComponentConversion -tuv) of a cube face and of a plane edge."""
PARITY = {"issues": [507], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_uvs = cmds.ls(cmds.polyListComponentConversion(cube + ".f[1]", fromFace=True, toUV=True), fl=True)
plane = cmds.polyPlane(w=2, h=2, sx=2, sy=2)[0]
out_plane_uvs = cmds.ls(cmds.polyListComponentConversion(plane + ".e[0]", fromEdge=True, toUV=True), fl=True)
