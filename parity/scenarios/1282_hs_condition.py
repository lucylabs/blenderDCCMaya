"""Hypershade > Create > General Utilities > Condition (shadingNode -asUtility condition): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/General Utilities/Condition']}

import maya.cmds as cmds

n = cmds.shadingNode("condition", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['operation', 'firstTerm', 'colorIfTrue', 'colorIfFalse']}
