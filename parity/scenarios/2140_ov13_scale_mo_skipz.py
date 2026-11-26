"""Constrain > Scale (scaleConstraint -mo -skip z) to a scaled locator."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Constrain/Scale']}

import maya.cmds as cmds

a = cmds.polyCube(n="a")[0]
t1 = cmds.spaceLocator(n="t1")[0]
t2 = cmds.spaceLocator(n="t2")[0]
cmds.move(2, 3, 1, t1)
cmds.move(-1, 0, 4, t2)
cmds.rotate(20, 40, 0, t1)
cmds.scale(1, 2, 1, a)
cmds.scaleConstraint(t1, a, mo=True, skip="z")
cmds.scale(2, 3, 4, t1)
out_s = cmds.getAttr(a + ".scale")
