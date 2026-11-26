"""Hypershade > Create > Math Utilities > Transformation > Multiply Vector By Matrix (shadingNode -asUtility multiplyVectorByMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Multiply Vector By Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("multiplyVectorByMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input', 'matrix']}
