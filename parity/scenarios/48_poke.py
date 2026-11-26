"""Edit Mesh > Poke Face on the top face (polyPoke, default)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyPoke(cube + ".f[1]", ch=1)
