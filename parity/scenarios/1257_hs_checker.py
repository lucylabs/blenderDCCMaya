"""Hypershade > Create > 2D Textures > Checker (shadingNode -asTexture checker): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/2D Textures/Checker']}

import maya.cmds as cmds

n = cmds.shadingNode("checker", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['color1', 'color2', 'contrast']}
