"""parentConstraint with two targets, weight 1 and 3 (-w on the second call): the result sits 3/4 of the way."""
PARITY = {"issues": [106], "tol": {"pos": 1e-3, "angle": 1e-2}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.spaceLocator(n="tgtA")[0]
b = cmds.spaceLocator(n="tgtB")[0]
cmds.move(0, 0, 0, a)
cmds.move(8, 4, 0, b)
cmds.rotate(0, 90, 0, b)
c = cmds.polyCube(n="box")[0]
con = cmds.parentConstraint(a, c)[0]
cmds.parentConstraint(b, c, weight=3)
out_targets = cmds.parentConstraint(con, q=True, targetList=True)
out_aliases = cmds.parentConstraint(con, q=True, weightAliasList=True)
out_weights = [cmds.getAttr(con + "." + w) for w in out_aliases]
out_pos = cmds.xform(c, q=True, ws=True, t=True)
