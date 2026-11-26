"""Hypershade > Create > 2D Textures > Ocean (shadingNode -asTexture ocean): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/2D Textures/Ocean']}

import maya.cmds as cmds

n = cmds.shadingNode("ocean", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['time', 'scale', 'alphaGain']}
