"""Hypershade > Create > 3D Textures > Wood (shadingNode -asTexture wood): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/3D Textures/Wood']}

import maya.cmds as cmds

n = cmds.shadingNode("wood", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['fillerColor', 'veinColor', 'veinSpread']}
