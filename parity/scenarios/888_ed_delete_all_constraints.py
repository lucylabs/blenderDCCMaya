"""Edit > Delete All by Type > Constraints (delete -all -constraints) with point and orient constraints."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Delete All by Type/Constraints']}

import maya.cmds as cmds

t = cmds.spaceLocator(n="target")[0]
cmds.move(2, 1, 0, t)
cmds.rotate(0, 30, 0, t)
a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.pointConstraint(t, a)
cmds.orientConstraint(t, b)
cmds.delete(all=True, constraints=True)
out_con = cmds.ls(type="constraint")
