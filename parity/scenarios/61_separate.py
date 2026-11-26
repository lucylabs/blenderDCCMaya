"""Mesh > Combine two cubes, then Mesh > Separate: names, parents and counts of the parts."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(2, 0, 0, b)
merged = cmds.polyUnite(a, b, ch=1)[0]
out_parts = cmds.polySeparate(merged, ch=1)
out_children = cmds.listRelatives(merged, children=True)
