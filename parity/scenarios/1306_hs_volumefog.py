"""Hypershade > Create > Volumetric Materials > Volume Fog (shadingNode -asShader volumeFog): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Volumetric Materials/Volume Fog']}

import maya.cmds as cmds

n = cmds.shadingNode("volumeFog", asShader=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['color', 'density']}
