"""Multi-Cut basics: polySplit across the front face of a cube, from the middle of e[0] to the middle of e[1]."""
PARITY = {"issues": [27], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polySplit(cube, insertpoint=[(0, 0.5), (1, 0.5)], ch=1)
