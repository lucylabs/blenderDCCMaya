"""Hypershade > Create > 2D Textures/2D Projection (shadingNode projection -asTexture)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/2D Textures/2D Projection']}

import maya.cmds as cmds

n = cmds.shadingNode("projection", asTexture=True)
out_n = n
out_type = cmds.nodeType(n)
