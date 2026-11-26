"""Hypershade > Create > Math Utilities > Comparison > Not (shadingNode -asUtility not): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Comparison/Not']}

import maya.cmds as cmds

n = cmds.shadingNode("not", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
