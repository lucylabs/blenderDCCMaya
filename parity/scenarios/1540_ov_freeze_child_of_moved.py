"""Modify > Freeze Transformations, all (makeIdentity -apply 1 -t 1 -r 1 -s 1) on a child of a moved group."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Freeze Transformations']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
g = cmds.group(c, n="grp")
cmds.move(0, 3, 0, g)
cmds.xform(c, t=(1, 0, 0), ro=(0, 45, 0), s=(1, 2, 1))
cmds.makeIdentity(c, apply=True, t=True, r=True, s=True)
out_t = cmds.getAttr(c + ".translate")[0]
out_rp = cmds.xform(c, q=True, ws=True, rp=True)
