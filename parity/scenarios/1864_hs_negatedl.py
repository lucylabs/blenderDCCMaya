"""Hypershade > Create > Math Linear Utilities > Operation > Negate Double Linear (shadingNode -asUtility negateDL): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Operation/Negate Double Linear']}

import maya.cmds as cmds

n = cmds.shadingNode("negateDL", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
