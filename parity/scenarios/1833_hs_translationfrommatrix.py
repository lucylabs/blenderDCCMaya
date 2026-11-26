"""Hypershade > Create > Math Utilities > Transformation > Translation From Matrix (shadingNode -asUtility translationFromMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Translation From Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("translationFromMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
