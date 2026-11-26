"""Hypershade > Create > Color Utilities > Surf. Luminance (shadingNode -asUtility surfaceLuminance): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Color Utilities/Surf. Luminance']}

import maya.cmds as cmds

n = cmds.shadingNode("surfaceLuminance", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['normalCamera']}
