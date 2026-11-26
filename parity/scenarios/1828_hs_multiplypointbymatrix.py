"""Hypershade > Create > Math Utilities > Transformation > Multiply Point By Matrix (shadingNode -asUtility multiplyPointByMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Multiply Point By Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("multiplyPointByMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input', 'matrix']}
