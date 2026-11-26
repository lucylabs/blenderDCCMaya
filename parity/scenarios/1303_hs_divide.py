"""Hypershade > Create > Math Utilities > Operation > Divide (shadingNode -asUtility divide): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Math Utilities/Operation/Divide']}

import maya.cmds as cmds

n = cmds.shadingNode("divide", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input1', 'input2']}
