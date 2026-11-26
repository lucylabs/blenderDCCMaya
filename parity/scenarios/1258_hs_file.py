"""Hypershade > Create > 2D Textures > File (shadingNode -asTexture file): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/2D Textures/File']}

import maya.cmds as cmds

n = cmds.shadingNode("file", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['colorGain', 'filterType', 'alphaIsLuminance']}
