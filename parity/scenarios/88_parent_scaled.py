"""parent under a uniformly scaled, rotated group and back to the world: translate / rotate / scale."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

grp = cmds.group(empty=True, n="grp")
cmds.move(1, 2, 0, grp)
cmds.rotate(0, 0, 45, grp)
cmds.scale(2, 2, 2, grp)
a = cmds.polyCube()[0]
cmds.move(3, 0, 0, a)
cmds.parent(a, grp)
out_t = cmds.getAttr(a + ".translate")[0]
out_r = cmds.getAttr(a + ".rotate")[0]
out_s = cmds.getAttr(a + ".scale")[0]
cmds.parent(a, world=True)
out_t2 = cmds.getAttr(a + ".translate")[0]
out_s2 = cmds.getAttr(a + ".scale")[0]
