"""Edit > Group (group -parent grp -name sub) of the sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Group']}

import maya.cmds as cmds

g = cmds.group(empty=True, n="grp")
a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.parent(a, c, g)
cmds.move(1, 0, 0, a)
cmds.move(0, 2, 0, c)
g2 = cmds.group(c, parent=g, name="sub")
out_ch = cmds.listRelatives(g, children=True)
out_rp = cmds.xform(g2, q=True, ws=True, rp=True)
