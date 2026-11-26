"""parentConstraint -edit -weight 0 on one of two targets: the object snaps to the other; weight aliases read back."""
PARITY = {"issues": [106], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.spaceLocator(n="tgtA")[0]
b = cmds.spaceLocator(n="tgtB")[0]
cmds.move(-2, 0, 0, a)
cmds.move(6, 0, 2, b)
c = cmds.polyCube(n="box")[0]
con = cmds.parentConstraint(a, b, c)[0]
out_mid = cmds.xform(c, q=True, ws=True, t=True)
cmds.parentConstraint(a, c, edit=True, weight=0)
out_w = [cmds.getAttr(con + "." + w) for w in cmds.parentConstraint(con, q=True, weightAliasList=True)]
out_pos = cmds.xform(c, q=True, ws=True, t=True)
