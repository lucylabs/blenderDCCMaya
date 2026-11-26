"""Hypershade > Create > General Utilities > Array Mapper (shadingNode -asUtility arrayMapper): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/General Utilities/Array Mapper']}

import maya.cmds as cmds

n = cmds.shadingNode("arrayMapper", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['minValue', 'maxValue']}
