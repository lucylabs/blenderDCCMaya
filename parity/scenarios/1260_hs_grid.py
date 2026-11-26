"""Hypershade > Create > 2D Textures > Grid (shadingNode -asTexture grid): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/2D Textures/Grid']}

import maya.cmds as cmds

n = cmds.shadingNode("grid", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['lineColor', 'fillerColor', 'uWidth']}
