"""Hypershade > Create > Math Utilities > Transformation > Add Matrix (shadingNode -asUtility addMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Add Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("addMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
