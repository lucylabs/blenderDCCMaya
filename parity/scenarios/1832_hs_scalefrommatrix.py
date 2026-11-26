"""Hypershade > Create > Math Utilities > Transformation > Scale From Matrix (shadingNode -asUtility scaleFromMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Scale From Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("scaleFromMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
