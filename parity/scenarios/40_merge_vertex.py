"""Edit Mesh > Merge (polyMergeVertex, threshold 1.5) on the two front top vertices of a cube."""
PARITY = {"issues": [530], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyMergeVertex(cube + ".vtx[2]", cube + ".vtx[3]", distance=1.5, alwaysMergeTwoVertices=False, ch=1)
