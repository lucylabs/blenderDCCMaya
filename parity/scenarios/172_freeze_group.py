"""Modify > Freeze Transformations on a moved, rotated, scaled group: the children's values and pivots."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(2, 0, 0, b)
grp = cmds.group(a, b, n="grp")
cmds.move(0, 1, 0, grp)
cmds.rotate(0, 90, 0, grp)
cmds.scale(2, 2, 2, grp)
cmds.makeIdentity(grp, apply=True, t=1, r=1, s=1, n=0)
out_b_t = cmds.getAttr(b + ".translate")[0]
out_b_rp = cmds.xform(b, q=True, ws=True, rp=True)
out_grp_rp = cmds.xform(grp, q=True, ws=True, rp=True)
