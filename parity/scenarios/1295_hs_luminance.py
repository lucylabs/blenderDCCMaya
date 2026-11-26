"""Hypershade > Create > Color Utilities > Luminance (shadingNode -asUtility luminance): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Color Utilities/Luminance']}

import maya.cmds as cmds

n = cmds.shadingNode("luminance", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['value']}
