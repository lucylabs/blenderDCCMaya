"""pointConstraint with three targets and weights 1 / 2 / 1 (-weight per call); position and weight aliases."""
PARITY = {"issues": [106], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

t = [cmds.spaceLocator(n=n)[0] for n in ("p0", "p1", "p2")]
for n, pos in zip(t, ((0, 0, 0), (4, 0, 0), (0, 4, 4))):
    cmds.move(pos[0], pos[1], pos[2], n)
c = cmds.polyCube(n="box")[0]
con = cmds.pointConstraint(t[0], c)[0]
cmds.pointConstraint(t[1], c, weight=2)
cmds.pointConstraint(t[2], c, weight=1)
out_aliases = cmds.pointConstraint(con, q=True, weightAliasList=True)
out_pos = cmds.xform(c, q=True, ws=True, t=True)
