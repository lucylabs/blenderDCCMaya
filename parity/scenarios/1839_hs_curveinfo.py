"""Hypershade > Create > Scalar Utilities > Curve Info (shadingNode -asUtility curveInfo): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Scalar Utilities/Curve Info']}

import maya.cmds as cmds

n = cmds.shadingNode("curveInfo", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
