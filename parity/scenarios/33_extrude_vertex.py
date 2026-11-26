"""Edit Mesh > Extrude on one cube vertex (polyExtrudeVertex, length 1, width 0.5)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyExtrudeVertex(cube + ".vtx[3]", length=1, width=0.5, divisions=1)
