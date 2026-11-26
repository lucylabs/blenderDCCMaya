"""Hypershade > Create > Scalar Utilities > Chooser (shadingNode -asUtility chooser): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Scalar Utilities/Chooser']}

import maya.cmds as cmds

n = cmds.shadingNode("chooser", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
