"""Hypershade > Create > Math Utilities > Transformation > Transpose Matrix (shadingNode -asUtility transposeMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Transpose Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("transposeMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inputMatrix']}
