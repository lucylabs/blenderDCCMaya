"""Create > NURBS Primitives > Cube (nurbsCube, menu defaults: the command's options with the menu's Y axis): six patches under a group."""
PARITY = {"issues": [11, 114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

out_nodes = cmds.nurbsCube(ax=(0, 1, 0))
out_children = cmds.listRelatives(out_nodes[0], children=True)
