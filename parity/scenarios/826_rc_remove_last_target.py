"""Remove Target on an orientConstraint's only target: the constraint node remains with no targets."""
PARITY = {"issues": [112, 280], "tol": {"out": 1e-4}, "skip": ["uvs"]}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.spaceLocator(n="tgtA")[0]
b = cmds.spaceLocator(n="tgtB")[0]
cmds.move(4, 0, 0, b)
cmds.move(0, 2, 0, a)
t = cmds.polyCube(n="box")[0]

cmds.rotate(0, 0, 30, a)
oc = cmds.orientConstraint(a, t)[0]
cmds.select(a, t)
mel.eval("RemoveConstraintTarget")
out_exists = cmds.objExists(oc)
out_targets = cmds.orientConstraint(t, q=True, targetList=True) if out_exists else None
out_rot = cmds.xform(t, q=True, ws=True, ro=True)
