"""Hypershade > Create > Color Utilities > Clamp (shadingNode -asUtility clamp): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Color Utilities/Clamp']}

import maya.cmds as cmds

n = cmds.shadingNode("clamp", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['min', 'max']}
