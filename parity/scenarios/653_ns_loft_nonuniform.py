"""loft of three circles -u 0 (chord-length parameterization, not uniform) -d 3."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.circle(nr=(0, 1, 0), r=2, n='c0')[0]
b = cmds.circle(nr=(0, 1, 0), r=1, n='c1')[0]
cmds.move(0, 4, 0, b)
c = cmds.circle(nr=(0, 1, 0), r=3, n='c2')[0]
cmds.move(0, 8, 0, c)
out_nodes = cmds.loft(a, b, c, u=False, d=3)
out_range = cmds.getAttr(out_nodes[0] + '.minMaxRangeV')[0]
