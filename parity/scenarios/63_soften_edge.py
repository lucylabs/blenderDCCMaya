"""Mesh Display > Soften Edge on a cube (polySoftEdge -a 180): per face-corner vertex normals."""
PARITY = {"issues": [342], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polySoftEdge(cube, angle=180, ch=1)
