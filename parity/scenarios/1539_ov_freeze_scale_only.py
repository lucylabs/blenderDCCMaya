"""Modify > Freeze Transformations, Scale only (makeIdentity -apply 1 -s 1) on a moved, rotated, scaled cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Freeze Transformations']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.xform(c, t=(1, 2, 3), ro=(10, 20, 30), s=(2, 1, 3))
cmds.makeIdentity(c, apply=True, t=False, r=False, s=True)
out_s = cmds.getAttr(c + ".scale")[0]
out_r = cmds.getAttr(c + ".rotate")[0]
