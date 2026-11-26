"""Edit Mesh > Add Divisions on the top face (polySubdivideFacet default: exponential, 1 level, quads)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polySubdivideFacet(cube + ".f[1]", divisions=1, mode=0, subdMethod=0, ch=1)
