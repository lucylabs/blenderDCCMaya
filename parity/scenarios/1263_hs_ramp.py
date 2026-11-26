"""Hypershade > Create > 2D Textures > Ramp (shadingNode -asTexture ramp): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/2D Textures/Ramp']}

import maya.cmds as cmds

n = cmds.shadingNode("ramp", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['type', 'interpolation']}
