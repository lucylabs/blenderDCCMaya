"""Hypershade > Create > 3D Textures > Solid Fractal (shadingNode -asTexture solidFractal): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/3D Textures/Solid Fractal']}

import maya.cmds as cmds

n = cmds.shadingNode("solidFractal", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['amplitude', 'ratio', 'threshold']}
