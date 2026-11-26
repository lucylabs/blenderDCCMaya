"""Constrain > Remove Target (tgtB and box selected) on a parentConstraint with two targets."""
PARITY = {"issues": [112, 280], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.spaceLocator(n="tgtA")[0]
b = cmds.spaceLocator(n="tgtB")[0]
cmds.move(4, 0, 0, b)
cmds.move(0, 2, 0, a)
t = cmds.polyCube(n="box")[0]

cmds.rotate(0, 90, 0, b)
pc = cmds.parentConstraint(a, b, t)[0]
cmds.select(b, t)
mel.eval("RemoveConstraintTarget")
out_targets = cmds.parentConstraint(pc, q=True, targetList=True)
out_pos = cmds.xform(t, q=True, ws=True, t=True)
out_rot = cmds.xform(t, q=True, ws=True, ro=True)
