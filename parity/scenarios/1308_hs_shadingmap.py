"""Hypershade > Create > Materials > Shading Map (shadingNode -asShader shadingMap): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Materials/Shading Map']}

import maya.cmds as cmds

n = cmds.shadingNode("shadingMap", asShader=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['color']}
