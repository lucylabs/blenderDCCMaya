"""Hypershade > Create > 2D Textures > Noise (shadingNode -asTexture noise): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/2D Textures/Noise']}

import maya.cmds as cmds

n = cmds.shadingNode("noise", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['threshold', 'amplitude', 'frequency']}
