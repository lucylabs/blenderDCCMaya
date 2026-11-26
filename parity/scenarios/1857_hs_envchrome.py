"""Hypershade > Create > Environment Textures > Env Chrome (shadingNode -asTexture envChrome): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Environment Textures/Env Chrome']}

import maya.cmds as cmds

n = cmds.shadingNode("envChrome", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
