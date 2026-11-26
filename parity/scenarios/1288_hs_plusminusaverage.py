"""Hypershade > Create > Math Utilities > Operation > Plus Minus Average (shadingNode -asUtility plusMinusAverage): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Math Utilities/Operation/Plus Minus Average']}

import maya.cmds as cmds

n = cmds.shadingNode("plusMinusAverage", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['operation']}
