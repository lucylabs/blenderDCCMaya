"""Hypershade > Create > Materials > Use Background (shadingNode -asShader useBackground): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Materials/Use Background']}

import maya.cmds as cmds

n = cmds.shadingNode("useBackground", asShader=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['specularColor', 'reflectivity']}
