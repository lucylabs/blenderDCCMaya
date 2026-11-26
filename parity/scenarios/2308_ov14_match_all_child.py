"""Modify > Match Transformations > Match All Transforms (matchTransform) of a cube to a child locator of a rotated group."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Match Transformations/Match All Transforms']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
shp = cmds.listRelatives(b, shapes=True)[0]
g = cmds.group(empty=True, n="grp")
cmds.rotate(0, 45, 0, g)
cmds.move(1, 0, 0, g)
l = cmds.spaceLocator(n="loc")[0]
cmds.parent(l, g)
cmds.move(2, 1, 0, l, os=True)
cmds.scale(1, 2, 1, l)
cmds.matchTransform(b, l)
out_ws = cmds.xform(b, q=True, ws=True, t=True)
out_ro = cmds.xform(b, q=True, ws=True, ro=True)
out_s = cmds.getAttr(b + ".scale")
