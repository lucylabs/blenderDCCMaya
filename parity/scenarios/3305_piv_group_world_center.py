"""Edit > Group, Group under World, Group pivot Center (group -world; the group's pivots at the children's bounding-box centre) of two children of a moved, rotated and scaled group."""
PARITY = {'skip': ['uvs'], 'menu': ['Edit/Group']}

import maya.cmds as cmds

a = cmds.polyCube(n="box")[0]
b = cmds.polySphere(n="ball")[0]
cmds.move(1, 0, 0, a)
cmds.move(0, 2, -1, b)
p = cmds.group(a, b, n="outer")
cmds.xform(p, t=(3, 1, 0), ro=(0, 30, 0), s=(2, 2, 2))
g = cmds.group(a, b, world=True, n="inner")
out_parent = cmds.listRelatives(g, parent=True)
out_rp = cmds.xform(g, q=True, ws=True, rp=True)
out_sp = cmds.xform(g, q=True, ws=True, sp=True)
out_t = cmds.xform(g, q=True, ws=True, t=True)
out_box = cmds.xform(a, q=True, ws=True, t=True)
