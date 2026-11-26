"""Modify > Match Transformations > Match Translation (matchTransform -pos) of a cube to a moved, rotated, scaled locator."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Modify/Match Transformations/Match Translation']}

import maya.cmds as cmds

t = cmds.spaceLocator(n="target")[0]
cmds.move(2, 3, -1, t)
cmds.rotate(10, 45, 0, t)
cmds.scale(2, 1, 0.5, t)
c = cmds.polyCube(n="box")[0]
cmds.matchTransform(c, t, pos=True)
