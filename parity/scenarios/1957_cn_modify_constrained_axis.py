"""Constrain > Modify Constrained Axis (ModifyConstraintAxis, defaults: skip none) on a point constraint that skipped X."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Constrain/Modify Constrained Axis...']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="a")[0]
b = cmds.polyCube(n="b")[0]
cmds.move(3, 1, 2, b)
cmds.pointConstraint(b, a, skip="x")
cmds.select(a)
mel.eval("ModifyConstraintAxis")
out_t = cmds.getAttr(a + ".translate")
