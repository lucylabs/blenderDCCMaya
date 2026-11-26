"""Hypershade > Create > Color Utilities > Remap Color (shadingNode -asUtility remapColor): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Color Utilities/Remap Color']}

import maya.cmds as cmds

n = cmds.shadingNode("remapColor", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inputMin', 'inputMax']}
