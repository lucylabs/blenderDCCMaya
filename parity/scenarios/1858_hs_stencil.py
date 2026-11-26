"""Hypershade > Create > General Utilities > Stencil (shadingNode -asUtility stencil): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/General Utilities/Stencil']}

import maya.cmds as cmds

n = cmds.shadingNode("stencil", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['mask', 'edgeBlend']}
