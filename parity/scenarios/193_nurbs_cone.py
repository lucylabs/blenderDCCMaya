"""Create > NURBS Primitives > Cone (cone, menu defaults: the command's options with the menu's Y axis)."""
PARITY = {"issues": [11, 114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

out_nodes = cmds.cone(ax=(0, 1, 0))
