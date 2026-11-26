"""Hypershade > Create > 3D Textures > Volume Noise (shadingNode -asTexture volumeNoise): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/3D Textures/Volume Noise']}

import maya.cmds as cmds

n = cmds.shadingNode("volumeNoise", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['threshold', 'amplitude', 'frequencyRatio']}
