"""Edit > Parent (parent, keep world transform) of a cube under a rotated, scaled group."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Parent']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.move(2, 1, 0, b)
g = cmds.group(empty=True, n="grp")
cmds.rotate(0, 45, 0, g)
cmds.scale(2, 2, 2, g)
cmds.move(1, 0, 0, g)
cmds.parent(b, g)
out_tr = cmds.getAttr(b + ".translate")
out_ro = cmds.getAttr(b + ".rotate")
out_s = cmds.getAttr(b + ".scale")
