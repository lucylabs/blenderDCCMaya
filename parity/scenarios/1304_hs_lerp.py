"""Hypershade > Create > Math Utilities > Operation > Lerp (shadingNode -asUtility lerp): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Math Utilities/Operation/Lerp']}

import maya.cmds as cmds

n = cmds.shadingNode("lerp", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input1', 'input2', 'weight']}
