"""Hypershade > Create > 2D Textures/Fluid Texture 2D (shadingNode fluidTexture2D -asTexture)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/2D Textures/Fluid Texture 2D']}

import maya.cmds as cmds

n = cmds.shadingNode("fluidTexture2D", asTexture=True)
out_n = n
out_type = cmds.nodeType(n)
out_p = cmds.listRelatives(n, parent=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
