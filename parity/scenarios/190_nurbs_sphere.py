"""Create > NURBS Primitives > Sphere (sphere, menu defaults: the command's options with the menu's Y axis): CVs, degrees, spans, forms."""
PARITY = {"issues": [11, 114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

out_nodes = cmds.sphere(ax=(0, 1, 0))
