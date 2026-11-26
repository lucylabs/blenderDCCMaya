"""Hypershade > Create > Layered Texture (shadingNode -asTexture layeredTexture): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Layered Texture']}

import maya.cmds as cmds

n = cmds.shadingNode("layeredTexture", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['alphaIsLuminance']}
