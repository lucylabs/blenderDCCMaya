"""spaceLocator (default and named, moved): names, shape names, default shape attributes."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

out_loc = cmds.spaceLocator()
loc2 = cmds.spaceLocator(n="target")[0]
cmds.move(1, 2, 3, loc2)
out_loc2_shape = cmds.listRelatives(loc2, shapes=True)
