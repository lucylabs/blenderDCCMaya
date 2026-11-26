"""Hypershade > Create > 2D Textures > Mandelbrot (shadingNode -asTexture mandelbrot): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/2D Textures/Mandelbrot']}

import maya.cmds as cmds

n = cmds.shadingNode("mandelbrot", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['centerU', 'centerV', 'alphaGain']}
