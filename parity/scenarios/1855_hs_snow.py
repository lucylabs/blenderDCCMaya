"""Hypershade > Create > 3D Textures > Snow (shadingNode -asTexture snow): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/3D Textures/Snow']}

import maya.cmds as cmds

n = cmds.shadingNode("snow", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['alphaGain', 'wrap']}
