"""Insert Edge Loop (polySplitRing, weight 0.5) on the 4-edge ring around the cube's X axis."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polySplitRing(cube + ".e[0:3]", ch=1, splitType=1, weight=0.5, smoothingAngle=30, fixQuads=1,
                              insertWithEdgeFlow=0)
