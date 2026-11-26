"""Edit Mesh > Duplicate (Duplicate Face) on the top face: polyChipOff -dup 1 then polySeparate, as the menu does."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_chip = cmds.polyChipOff(cube + ".f[1]", duplicate=True, keepFacesTogether=True, ch=1)
out_parts = cmds.polySeparate(cube, ch=1)
out_children = cmds.listRelatives(cube, children=True)
