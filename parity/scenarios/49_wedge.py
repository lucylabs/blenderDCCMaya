"""Edit Mesh > Wedge: the top face around its back edge e[2], 90 degrees, 4 divisions."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyWedgeFace(cube + ".f[1]", edge=2, wedgeAngle=90, divisions=4, ch=1)
