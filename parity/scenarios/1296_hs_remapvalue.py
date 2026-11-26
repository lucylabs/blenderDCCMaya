"""Hypershade > Create > Color Utilities > Remap Value (shadingNode -asUtility remapValue): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Color Utilities/Remap Value']}

import maya.cmds as cmds

n = cmds.shadingNode("remapValue", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inputMin', 'inputMax', 'outputMin', 'outputMax']}
