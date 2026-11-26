"""Modify > Center Pivot (xform -cp) of a rotated cube whose vertices were moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Center Pivot']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
cmds.rotate(0, 0, 45, b)
cmds.move(2, 0, 0, b + ".vtx[0:7]", r=True, os=True)
cmds.xform(b, centerPivots=True)
out_rp = cmds.xform(b, q=True, ws=True, rp=True)
out_lrp = cmds.xform(b, q=True, os=True, rp=True)
