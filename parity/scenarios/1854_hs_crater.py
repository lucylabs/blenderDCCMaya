"""Hypershade > Create > 3D Textures > Crater (shadingNode -asTexture crater): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/3D Textures/Crater']}

import maya.cmds as cmds

n = cmds.shadingNode("crater", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['alphaGain', 'wrap']}
