"""Hypershade > Create > General Utilities > Sampler Info (shadingNode -asUtility samplerInfo): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/General Utilities/Sampler Info']}

import maya.cmds as cmds

n = cmds.shadingNode("samplerInfo", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['facingRatio']}
