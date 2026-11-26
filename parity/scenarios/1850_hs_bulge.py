"""Hypershade > Create > 2D Textures > Bulge (shadingNode -asTexture bulge): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/2D Textures/Bulge']}

import maya.cmds as cmds

n = cmds.shadingNode("bulge", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['uWidth', 'vWidth', 'alphaGain']}
