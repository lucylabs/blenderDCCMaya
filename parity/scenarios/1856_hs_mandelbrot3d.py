"""Hypershade > Create > 3D Textures > Mandelbrot 3D (shadingNode -asTexture mandelbrot3D): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/3D Textures/Mandelbrot 3D']}

import maya.cmds as cmds

n = cmds.shadingNode("mandelbrot3D", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['alphaGain', 'wrap']}
