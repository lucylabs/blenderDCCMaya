"""Edit > Duplicate (duplicate -returnRootsOnly) of a child cube: the copy stays under the parent."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Duplicate']}

import maya.cmds as cmds

g = cmds.group(empty=True, n="grp")
a = cmds.polyCube(n="box")[0]
c = cmds.polySphere(n="ball")[0]
cmds.parent(a, c, g)
cmds.move(1, 0, 0, a)
cmds.move(0, 2, 0, c)
out_d = cmds.duplicate(a, returnRootsOnly=True)
out_par = cmds.listRelatives(out_d[0], parent=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
