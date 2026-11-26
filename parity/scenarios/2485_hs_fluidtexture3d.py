"""Hypershade > Create > 3D Textures/Fluid Texture 3D (shadingNode fluidTexture3D -asTexture)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/3D Textures/Fluid Texture 3D']}

import maya.cmds as cmds

n = cmds.shadingNode("fluidTexture3D", asTexture=True)
out_n = n
out_type = cmds.nodeType(n)
out_p = cmds.listRelatives(n, parent=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
