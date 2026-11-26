"""Edit > Group: two world cubes (group1 at origin), a child under a moved parent (group stays under it), and group -w."""
PARITY = {"issues": [359], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polyCube()[0]
cmds.move(3, 0, 0, b)
g1 = cmds.group(a, b)
par = cmds.spaceLocator(n="par")[0]
cmds.move(0, 5, 0, par)
c = cmds.polyCube()[0]
cmds.parent(c, par)
g2 = cmds.group(c)
d = cmds.polyCube()[0]
cmds.parent(d, par)
g3 = cmds.group(d, world=True)
out_groups = [g1, g2, g3]
out_parents = [cmds.listRelatives(g, parent=True) for g in out_groups]
out_g1_rp = cmds.xform(g1, q=True, ws=True, rp=True)
