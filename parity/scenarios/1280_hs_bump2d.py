"""Hypershade > Create > General Utilities > Bump 2d (shadingNode -asUtility bump2d): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/General Utilities/Bump 2d']}

import maya.cmds as cmds

n = cmds.shadingNode("bump2d", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['bumpDepth', 'bumpInterp']}
