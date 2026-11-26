"""Mesh > Fill Hole (polyCloseBorder) on a cube with its top face deleted."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.delete(cube + ".f[1]")
out_node = cmds.polyCloseBorder(cube, ch=1)
