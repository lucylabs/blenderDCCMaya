"""Hypershade > Create > Environment Textures > Env Sky (shadingNode -asTexture envSky): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Environment Textures/Env Sky']}

import maya.cmds as cmds

n = cmds.shadingNode("envSky", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['totalBrightness', 'elevation']}
