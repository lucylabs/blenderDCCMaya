"""Hypershade > Create > Color Utilities > Rgb To Hsv (shadingNode -asUtility rgbToHsv): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Color Utilities/Rgb To Hsv']}

import maya.cmds as cmds

n = cmds.shadingNode("rgbToHsv", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inRgb']}
