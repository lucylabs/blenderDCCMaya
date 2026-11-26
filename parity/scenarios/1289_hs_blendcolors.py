"""Hypershade > Create > Color Utilities > Blend Colors (shadingNode -asUtility blendColors): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Color Utilities/Blend Colors']}

import maya.cmds as cmds

n = cmds.shadingNode("blendColors", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['blender', 'color1', 'color2']}
