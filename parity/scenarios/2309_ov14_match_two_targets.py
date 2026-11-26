"""Modify > Match Transformations > Match Translation (matchTransform -position) to two locators: their average."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Match Transformations/Match Translation']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
l1 = cmds.spaceLocator(n="l1")[0]
l2 = cmds.spaceLocator(n="l2")[0]
cmds.move(2, 0, 0, l1)
cmds.move(0, 4, 2, l2)
cmds.matchTransform(b, l1, l2, position=True)
out_ws = cmds.xform(b, q=True, ws=True, t=True)
