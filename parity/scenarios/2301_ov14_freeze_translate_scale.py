"""Modify > Freeze Transformations (makeIdentity -apply -translate -scale, rotate kept)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Freeze Transformations']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.move(1, 2, 3, b)
cmds.rotate(10, 20, 30, b)
cmds.scale(2, 1, 3, b)
cmds.makeIdentity(b, apply=True, translate=True, scale=True)
out_tr = cmds.getAttr(b + ".translate")
out_ro = cmds.getAttr(b + ".rotate")
out_s = cmds.getAttr(b + ".scale")
