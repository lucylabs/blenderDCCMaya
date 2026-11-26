"""Hypershade > Create > 2D Textures > Water (shadingNode -asTexture water): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/2D Textures/Water']}

import maya.cmds as cmds

n = cmds.shadingNode("water", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['numberOfWaves', 'waveTime']}
