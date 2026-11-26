"""Hypershade > Create > Math Utilities > Operation > Multiply (shadingNode -asUtility multiply): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Math Utilities/Operation/Multiply']}

import maya.cmds as cmds

n = cmds.shadingNode("multiply", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
