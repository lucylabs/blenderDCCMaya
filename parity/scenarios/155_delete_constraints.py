"""Edit > Delete by Type > Constraints (delete -constraints): the cube stays where the constraint put it."""
PARITY = {"issues": [280], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cmds.move(3, 2, 1, loc)
cube = cmds.polyCube()[0]
cmds.pointConstraint(loc, cube)
cmds.delete(cube, constraints=True)
cmds.move(-1, 0, 0, loc)
out_t = cmds.getAttr(cube + ".translate")[0]
