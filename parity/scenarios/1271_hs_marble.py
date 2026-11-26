"""Hypershade > Create > 3D Textures > Marble (shadingNode -asTexture marble): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/3D Textures/Marble']}

import maya.cmds as cmds

n = cmds.shadingNode("marble", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['fillerColor', 'veinColor', 'veinWidth']}
