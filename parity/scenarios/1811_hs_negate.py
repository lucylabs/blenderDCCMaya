"""Hypershade > Create > Math Utilities > Operation > Negate (shadingNode -asUtility negate): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Operation/Negate']}

import maya.cmds as cmds

n = cmds.shadingNode("negate", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
