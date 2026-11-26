"""Hypershade > Create > Scalar Utilities > Choice (shadingNode -asUtility choice): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Scalar Utilities/Choice']}

import maya.cmds as cmds

n = cmds.shadingNode("choice", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['selector']}
