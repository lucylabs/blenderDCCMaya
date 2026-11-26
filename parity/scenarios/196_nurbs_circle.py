"""Create > NURBS Primitives > Circle (circle, menu defaults: the command's options with the menu's Y axis): 8 periodic cubic spans."""
PARITY = {"issues": [11, 114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

out_nodes = cmds.circle(nr=(0, 1, 0))
