"""Edit > Ungroup a moved, rotated group of two cubes (preserve position): children's values and parents."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(2, 0, 0, b)
grp = cmds.group(a, b, n="grp")
cmds.move(0, 3, 0, grp)
cmds.rotate(0, 90, 0, grp)
cmds.ungroup(grp)
out_a_t = cmds.getAttr(a + ".translate")[0]
out_a_r = cmds.getAttr(a + ".rotate")[0]
out_b_t = cmds.getAttr(b + ".translate")[0]
out_exists = cmds.objExists("grp")
