"""Hypershade > Create > Environment Textures > Env Ball (shadingNode -asTexture envBall): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Environment Textures/Env Ball']}

import maya.cmds as cmds

n = cmds.shadingNode("envBall", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['eyeSpace', 'reflect']}
