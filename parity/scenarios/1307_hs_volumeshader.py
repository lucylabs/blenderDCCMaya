"""Hypershade > Create > Volumetric Materials > Volume Shader (shadingNode -asShader volumeShader): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Volumetric Materials/Volume Shader']}

import maya.cmds as cmds

n = cmds.shadingNode("volumeShader", asShader=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['outColor']}
