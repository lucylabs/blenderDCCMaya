"""parent -r keeps the local values (the child jumps), parent -a (default) keeps the world position."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}  # UVs: see 01_poly_cube (cmds.polyCube UV layout)

import maya.cmds as cmds

grp = cmds.group(empty=True, n="grp")
cmds.move(5, 0, 0, grp)
cmds.rotate(0, 90, 0, grp)
a = cmds.polyCube(n="relCube")[0]
cmds.move(1, 0, 0, a)
cmds.parent(a, grp, relative=True)
out_rel_t = cmds.getAttr(a + ".translate")[0]
out_rel_ws = cmds.xform(a, q=True, ws=True, t=True)
b = cmds.polyCube(n="absCube")[0]
cmds.move(1, 0, 0, b)
cmds.parent(b, grp, absolute=True)
out_abs_t = cmds.getAttr(b + ".translate")[0]
out_abs_r = cmds.getAttr(b + ".rotate")[0]
