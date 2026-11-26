"""Hypershade > Create > 3D Textures > Brownian (shadingNode -asTexture brownian): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/3D Textures/Brownian']}

import maya.cmds as cmds

n = cmds.shadingNode("brownian", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['lacunarity', 'increment', 'octaves']}
