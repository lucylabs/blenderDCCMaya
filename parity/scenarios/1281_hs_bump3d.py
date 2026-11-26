"""Hypershade > Create > General Utilities > Bump 3d (shadingNode -asUtility bump3d): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/General Utilities/Bump 3d']}

import maya.cmds as cmds

n = cmds.shadingNode("bump3d", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['bumpDepth']}
