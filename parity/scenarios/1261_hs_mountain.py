"""Hypershade > Create > 2D Textures > Mountain (shadingNode -asTexture mountain): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/2D Textures/Mountain']}

import maya.cmds as cmds

n = cmds.shadingNode("mountain", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['snowColor', 'rockColor', 'amplitude']}
