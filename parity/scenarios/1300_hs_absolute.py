"""Hypershade > Create > Math Utilities > Operation > Absolute (shadingNode -asUtility absolute): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Math Utilities/Operation/Absolute']}

import maya.cmds as cmds

n = cmds.shadingNode("absolute", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
