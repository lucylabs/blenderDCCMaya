"""Hypershade > Create > 3D Textures > Stucco (shadingNode -asTexture stucco): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/3D Textures/Stucco']}

import maya.cmds as cmds

n = cmds.shadingNode("stucco", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['shaker', 'channel1']}
