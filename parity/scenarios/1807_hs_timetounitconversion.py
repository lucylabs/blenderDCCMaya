"""Hypershade > Create > Math Utilities > Conversion > Time To Unit Conversion (shadingNode -asUtility timeToUnitConversion): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Conversion/Time To Unit Conversion']}

import maya.cmds as cmds

n = cmds.shadingNode("timeToUnitConversion", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
