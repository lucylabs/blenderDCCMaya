"""Edit > Delete by Type > Constraints (delete -constraints) on a parent-constrained cube: pose kept."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit/Delete by Type/Constraints']}

import maya.cmds as cmds

t = cmds.spaceLocator(n="target")[0]
cmds.move(2, 1, 0, t)
cmds.rotate(0, 30, 0, t)
c = cmds.polyCube(n="box")[0]
cmds.parentConstraint(t, c)
cmds.delete(c, constraints=True)
out_con = cmds.ls(type="constraint")
out_t = cmds.getAttr(c + ".translate")[0]
