"""Crease 2 on the 4 top edges of a cube, then Mesh > Smooth (dv 1): the smoothed shape keeps the hard top."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polyCrease(cube + ".e[1]", cube + ".e[2]", cube + ".e[6]", cube + ".e[7]", value=2)
out_node = cmds.polySmooth(cube, divisions=1, ch=1)
