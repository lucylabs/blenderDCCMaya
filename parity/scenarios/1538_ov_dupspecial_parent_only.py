"""Edit > Duplicate Special, Parent Only (duplicate -po) on a group with two cubes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Duplicate Special']}

import maya.cmds as cmds

a = cmds.polyCube(n="a")[0]
b = cmds.polyCube(n="b")[0]
g = cmds.group(a, b, n="grp")
cmds.move(1, 2, 3, g)
d = cmds.duplicate(g, po=True)
out_d = d
out_kids = cmds.listRelatives(d[0], children=True)
