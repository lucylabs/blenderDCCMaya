"""Hypershade > Create > Volumetric Materials/Fluid Shape (shadingNode fluidShape -asShader)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Volumetric Materials/Fluid Shape']}

import maya.cmds as cmds

n = cmds.shadingNode("fluidShape", asShader=True)
out_n = n
out_type = cmds.nodeType(n)
out_p = cmds.listRelatives(n, parent=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
