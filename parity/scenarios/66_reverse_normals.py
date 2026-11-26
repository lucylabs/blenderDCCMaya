"""Mesh Display > Reverse (polyNormal -nm 0) on a cube's top face and on a whole plane."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyNormal(cube + ".f[1]", normalMode=0, userNormalMode=0, ch=1)
plane = cmds.polyPlane(sx=1, sy=1)[0]
cmds.move(3, 0, 0, plane)
cmds.polyNormal(plane, normalMode=0, userNormalMode=0, ch=1)
