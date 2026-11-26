"""Edit Mesh > Chip Off on the top face (polyChipOff -dup 0) moved up 0.5."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyChipOff(cube + ".f[1]", duplicate=False, keepFacesTogether=True, translateY=0.5, ch=1)
