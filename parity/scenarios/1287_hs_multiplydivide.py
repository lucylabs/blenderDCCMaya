"""Hypershade > Create > Math Utilities > Operation > Multiply Divide (shadingNode -asUtility multiplyDivide): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Math Utilities/Operation/Multiply Divide']}

import maya.cmds as cmds

n = cmds.shadingNode("multiplyDivide", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['operation', 'input1', 'input2']}
