"""Hypershade > Create > 3D Textures > Rock (shadingNode -asTexture rock): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/3D Textures/Rock']}

import maya.cmds as cmds

n = cmds.shadingNode("rock", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['color1', 'color2', 'grainSize']}
