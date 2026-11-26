"""Modify > Reorder Rotation (xform -rotateOrder zxy -preserve) keeps the orientation."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Modify/Reorder Rotation...']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.rotate(30, 45, 60, c)
cmds.xform(c, rotateOrder="zxy", preserve=True)
out_r = cmds.getAttr(c + ".rotate")[0]
out_ro = cmds.getAttr(c + ".rotateOrder")
