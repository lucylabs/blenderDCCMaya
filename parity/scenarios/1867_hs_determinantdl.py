"""Hypershade > Create > Math Linear Utilities > Transformation > Determinant Double Linear (shadingNode -asUtility determinantDL): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Transformation/Determinant Double Linear']}

import maya.cmds as cmds

n = cmds.shadingNode("determinantDL", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
