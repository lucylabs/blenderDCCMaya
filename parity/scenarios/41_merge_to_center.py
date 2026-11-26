"""Merge the 4 top vertices of a cube to their center (polyMergeVertex with a large threshold)."""
PARITY = {"issues": [530], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyMergeVertex(cube + ".vtx[2:5]", distance=1000, ch=1)
