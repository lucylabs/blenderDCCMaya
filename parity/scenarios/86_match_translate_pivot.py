"""matchTransform -pos only, with a moved pivot on the source (pivots flag)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(4, 1, -2, b)
cmds.rotate(0, 45, 0, b)
cmds.matchTransform(a, b, position=True)
out_pos_only = cmds.getAttr(a + ".translate")[0]
out_rot_unchanged = cmds.getAttr(a + ".rotate")[0]
