"""pointConstraint with two targets, then -remove tgtB: one target, box at tgtA."""
PARITY = {"issues": [112, 280], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.spaceLocator(n="tgtA")[0]
b = cmds.spaceLocator(n="tgtB")[0]
cmds.move(4, 0, 0, b)
cmds.move(0, 2, 0, a)
t = cmds.polyCube(n="box")[0]

pc = cmds.pointConstraint(a, b, t)[0]
out_before = cmds.xform(t, q=True, ws=True, t=True)
cmds.pointConstraint(b, t, e=True, remove=True)
out_targets = cmds.pointConstraint(pc, q=True, targetList=True)
out_pos = cmds.xform(t, q=True, ws=True, t=True)
