"""Edit > Parent a cube under a moved, rotated locator, then Unparent (parent -w): values kept in world space."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

loc = cmds.spaceLocator()[0]
cmds.move(2, 1, 0, loc)
cmds.rotate(0, 90, 0, loc)
cube = cmds.polyCube()[0]
cmds.move(1, 0, 3, cube)
cmds.parent(cube, loc)
out_t_parented = cmds.getAttr(cube + ".translate")[0]
out_r_parented = cmds.getAttr(cube + ".rotate")[0]
cmds.parent(cube, world=True)
out_t_world = cmds.getAttr(cube + ".translate")[0]
out_parent = cmds.listRelatives(cube, parent=True)
