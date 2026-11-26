"""Hypershade > Create > 2D Textures/2D Stencil (shadingNode stencil -asTexture)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/2D Textures/2D Stencil']}

import maya.cmds as cmds

n = cmds.shadingNode("stencil", asTexture=True)
out_n = n
out_type = cmds.nodeType(n)
