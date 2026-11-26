"""parent -add: a cube's transform added under a second group as an instance (two DAG paths); listRelatives
-allParents, ls -long."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
g1 = cmds.group(c, n="g1")
g2 = cmds.group(empty=True, n="g2")
cmds.move(5, 0, 0, g2)
cmds.parent("g1|box", g2, add=True)
out_parents = sorted(cmds.listRelatives("g1|box", allParents=True))
out_long = sorted(cmds.ls("box", long=True))
out_pos = [cmds.xform("g1|box", q=True, ws=True, t=True), cmds.xform("g2|box", q=True, ws=True, t=True)]
