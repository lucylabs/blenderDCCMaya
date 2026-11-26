"""Hypershade > Create > Math Utilities > Conversion > Unit To Time Conversion (shadingNode -asUtility unitToTimeConversion): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Conversion/Unit To Time Conversion']}

import maya.cmds as cmds

n = cmds.shadingNode("unitToTimeConversion", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
