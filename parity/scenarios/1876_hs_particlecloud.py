"""Hypershade > Create > Volumetric Materials > Particle Cloud (shadingNode -asShader particleCloud): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Volumetric Materials/Particle Cloud']}

import maya.cmds as cmds

n = cmds.shadingNode("particleCloud", asShader=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['density', 'glowIntensity']}
