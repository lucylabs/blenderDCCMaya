"""Separate pivots: rotateAxis and shear (xform -ra -sh), pivots moved, a child under it, then Freeze Transformations."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
k = cmds.polyCube(n="kid", w=0.5, h=0.5, d=0.5)[0]
cmds.parent(k, c)
cmds.move(0, 2, 0, k, r=True)
cmds.rotate(0, 0, 30, c)
cmds.scale(2, 1, 1, c)
cmds.xform(c, ra=(10, 20, 30), sh=(0.5, 0.25, 0.1))
cmds.xform(c, rp=(1, 2, 3), sp=(0, 1, 0))
out_before = cmds.xform(c, q=True, ws=True, piv=True)
out_r = cmds.getAttr(c + ".rotate")[0]
cmds.makeIdentity(c, apply=True, t=1, r=1, s=1)
out_rp = cmds.getAttr(c + ".rotatePivot")[0]
out_sp = cmds.getAttr(c + ".scalePivot")[0]
out_kid = cmds.xform(k, q=True, ws=True, rp=True)
