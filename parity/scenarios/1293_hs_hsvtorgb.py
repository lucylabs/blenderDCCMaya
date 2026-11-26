"""Hypershade > Create > Color Utilities > Hsv To Rgb (shadingNode -asUtility hsvToRgb): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Color Utilities/Hsv To Rgb']}

import maya.cmds as cmds

n = cmds.shadingNode("hsvToRgb", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inHsv']}
