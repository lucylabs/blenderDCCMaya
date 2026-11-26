"""Edit > Group (group -relative) of a moved child: it keeps its local values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Group']}

import maya.cmds as cmds

g = cmds.group(empty=True, n="grp")
a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.parent(a, c, g)
cmds.move(1, 0, 0, a)
cmds.move(0, 2, 0, c)
cmds.move(0, 0, 5, g)
g2 = cmds.group(a, relative=True, n="g2")
out_p = cmds.listRelatives(g2, parent=True)
out_tr = cmds.getAttr(a + ".translate")
out_rp = cmds.xform(g2, q=True, ws=True, rp=True)
