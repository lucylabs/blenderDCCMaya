"""Hypershade > Create > Scalar Utilities > Float Mask (shadingNode -asUtility floatMask): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Scalar Utilities/Float Mask']}

import maya.cmds as cmds

cmds.loadPlugin("lookdevKit", quiet=True)
n = cmds.shadingNode("floatMask", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inFloat', 'mask']}
