"""Modify > Freeze Transformations, Rotate (makeIdentity -apply 1 -r 1) on a rotated joint (into joint orient)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Freeze Transformations']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 0), n="j2")
cmds.setAttr(j1 + ".rotateZ", 30)
cmds.makeIdentity(j1, apply=True, r=True)
out_r = cmds.getAttr(j1 + ".rotate")[0]
out_jo = cmds.getAttr(j1 + ".jointOrient")[0]
