"""Match Transformations > Match Rotation (matchTransform -rot) onto a rotated locator under a rotated parent."""
PARITY = {"issues": [338], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

par = cmds.spaceLocator(n="par")[0]
cmds.rotate(0, 30, 0, par)
loc = cmds.spaceLocator()[0]
cmds.parent(loc, par)
cmds.rotate(20, 0, 10, loc, os=True)
cube = cmds.polyCube()[0]
cmds.move(3, 0, 0, cube)
cmds.matchTransform(cube, loc, rotation=True)
out_r = cmds.getAttr(cube + ".rotate")[0]
out_t = cmds.getAttr(cube + ".translate")[0]
