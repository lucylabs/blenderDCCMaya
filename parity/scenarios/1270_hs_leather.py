"""Hypershade > Create > 3D Textures > Leather (shadingNode -asTexture leather): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/3D Textures/Leather']}

import maya.cmds as cmds

n = cmds.shadingNode("leather", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['cellColor', 'creaseColor', 'cellSize']}
