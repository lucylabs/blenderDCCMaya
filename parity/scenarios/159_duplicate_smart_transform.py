"""Edit > Duplicate with Transform (duplicate -st): duplicate, move 2 in X, then two smart duplicates."""
PARITY = {"issues": [175], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
cmds.select(cube)
d1 = cmds.duplicate(rr=True)[0]
cmds.move(2, 0, 0, d1, r=True)
d2 = cmds.duplicate(st=True)[0]
d3 = cmds.duplicate(st=True)[0]
out_names = [d1, d2, d3]
out_tx = [cmds.getAttr(n + ".translateX") for n in out_names]
