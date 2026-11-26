"""Hypershade > Create > Math Utilities > Transformation > Mult Matrix (shadingNode -asUtility multMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Mult Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("multMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
