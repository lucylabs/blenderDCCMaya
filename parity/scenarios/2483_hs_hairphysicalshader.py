"""Hypershade > Create > Materials/Hair Physical Shader (shadingNode hairPhysicalShader -asShader)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Materials/Hair Physical Shader']}

import maya.cmds as cmds

cmds.loadPlugin("hairPhysicalShader", quiet=True)
n = cmds.shadingNode("hairPhysicalShader", asShader=True)
out_n = n
out_type = cmds.nodeType(n)
out_p = cmds.listRelatives(n, parent=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
