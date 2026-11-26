"""Hypershade > Create > 2D Textures > Movie (shadingNode -asTexture movie): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/2D Textures/Movie']}

import maya.cmds as cmds

n = cmds.shadingNode("movie", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['colorGain', 'useFrameExtension']}
