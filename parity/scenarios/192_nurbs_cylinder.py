"""Create > NURBS Primitives > Cylinder (cylinder, menu defaults: the command's options with the menu's Y axis: no caps)."""
PARITY = {"issues": [11, 114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

out_nodes = cmds.cylinder(ax=(0, 1, 0))
