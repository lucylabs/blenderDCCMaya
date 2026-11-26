"""Hypershade > Create > Math Utilities > Transformation > Determinant (shadingNode -asUtility determinant): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Determinant']}

import maya.cmds as cmds

n = cmds.shadingNode("determinant", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
