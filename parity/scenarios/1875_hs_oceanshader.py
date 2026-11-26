"""Hypershade > Create > Materials > Ocean Shader (shadingNode -asShader oceanShader): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Materials/Ocean Shader']}

import maya.cmds as cmds

n = cmds.shadingNode("oceanShader", asShader=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['translucence', 'translucenceDepth']}
