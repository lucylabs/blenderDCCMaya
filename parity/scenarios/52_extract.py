"""Edit Mesh > Extract: polyChipOff -dup 0 on two faces, then polySeparate; names of the parts."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.polyChipOff(cube + ".f[1]", cube + ".f[4]", duplicate=False, keepFacesTogether=True, ch=1)
out_parts = cmds.polySeparate(cube, ch=1)
out_children = cmds.listRelatives(cube, children=True)
