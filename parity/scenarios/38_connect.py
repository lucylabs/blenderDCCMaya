"""Edit Mesh > Connect (polyConnectComponents) on two opposite edges of the front face."""
PARITY = {"issues": [322, 421], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyConnectComponents(cube + ".e[0]", cube + ".e[1]", ch=1, insertWithEdgeFlow=False, adjustEdgeFlow=1)
