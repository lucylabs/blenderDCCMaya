"""Hypershade > Create > General Utilities > Reverse (shadingNode -asUtility reverse): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/General Utilities/Reverse']}

import maya.cmds as cmds

n = cmds.shadingNode("reverse", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input', 'output']}
