"""Hypershade > Create > Color Utilities > Contrast (shadingNode -asUtility contrast): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Color Utilities/Contrast']}

import maya.cmds as cmds

n = cmds.shadingNode("contrast", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['contrast', 'bias']}
