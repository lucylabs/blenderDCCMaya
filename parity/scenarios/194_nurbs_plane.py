"""Create > NURBS Primitives > Plane (nurbsPlane, menu defaults: the command's options with the menu's Y axis)."""
PARITY = {"issues": [11, 114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

out_nodes = cmds.nurbsPlane(ax=(0, 1, 0))
