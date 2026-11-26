"""Hypershade > Create > Color Utilities > Remap Hsv (shadingNode -asUtility remapHsv): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Color Utilities/Remap Hsv']}

import maya.cmds as cmds

n = cmds.shadingNode("remapHsv", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inputMin', 'inputMax']}
