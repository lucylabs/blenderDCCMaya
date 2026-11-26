"""Hypershade > Create > Math Utilities > Comparison > And (shadingNode -asUtility and): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Comparison/And']}

import maya.cmds as cmds

n = cmds.shadingNode("and", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input1', 'input2']}
