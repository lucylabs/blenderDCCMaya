"""Hypershade > Create > Math Utilities > Transformation > Weighted Add Matrix (shadingNode -asUtility wtAddMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Weighted Add Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("wtAddMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
