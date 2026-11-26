"""Hypershade > Create > Math Utilities > Comparison > Or (shadingNode -asUtility or): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Comparison/Or']}

import maya.cmds as cmds

n = cmds.shadingNode("or", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input1', 'input2']}
