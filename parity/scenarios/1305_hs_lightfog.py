"""Hypershade > Create > Volumetric Materials > Light Fog (shadingNode -asShader lightFog): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Volumetric Materials/Light Fog']}

import maya.cmds as cmds

n = cmds.shadingNode("lightFog", asShader=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['color', 'density']}
