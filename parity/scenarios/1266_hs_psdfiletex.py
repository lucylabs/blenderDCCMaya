"""Hypershade > Create > 2D Textures > PSD File (shadingNode -asTexture psdFileTex): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/2D Textures/PSD File']}

import maya.cmds as cmds

n = cmds.shadingNode("psdFileTex", asTexture=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['colorGain', 'filterType']}
