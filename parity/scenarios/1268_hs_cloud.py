"""Hypershade > Create > 3D Textures > Cloud (shadingNode -asTexture cloud): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/3D Textures/Cloud']}

import maya.cmds as cmds

n = cmds.shadingNode("cloud", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['color1', 'color2', 'contrast']}
