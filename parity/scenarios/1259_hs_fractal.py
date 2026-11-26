"""Hypershade > Create > 2D Textures > Fractal (shadingNode -asTexture fractal): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/2D Textures/Fractal']}

import maya.cmds as cmds

n = cmds.shadingNode("fractal", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['amplitude', 'ratio', 'threshold']}
