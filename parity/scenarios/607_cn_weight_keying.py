"""Keyed constraint weights (space switch): W0 1 -> 0 and W1 0 -> 1 over frames 1-10; sampled positions."""
PARITY = {"issues": [106], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.spaceLocator(n="tgtA")[0]
b = cmds.spaceLocator(n="tgtB")[0]
cmds.move(0, 0, 0, a)
cmds.move(10, 0, 0, b)
c = cmds.polyCube(n="box")[0]
con = cmds.pointConstraint(a, b, c)[0]
wa, wb = cmds.pointConstraint(con, q=True, weightAliasList=True)
cmds.setKeyframe(con, attribute=wa, t=1, v=1)
cmds.setKeyframe(con, attribute=wa, t=10, v=0)
cmds.setKeyframe(con, attribute=wb, t=1, v=0)
cmds.setKeyframe(con, attribute=wb, t=10, v=1)
out_aliases = [wa, wb]
out_samples = {}
for f in (1, 4, 10):
    cmds.currentTime(f)
    out_samples[str(f)] = cmds.xform(c, q=True, ws=True, t=True)
cmds.currentTime(4)
