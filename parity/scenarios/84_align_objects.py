"""Modify > Snap Align Objects > Align Objects (align -x min -atl): left sides of two cubes to the last one."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube(w=2)[0]
cmds.move(3, 1, 0, a)
cmds.move(-2, 0, 1, b)
cmds.align(a, b, x="min", alignToLead=True)
out_a = cmds.getAttr(a + ".translate")[0]
out_b = cmds.getAttr(b + ".translate")[0]
