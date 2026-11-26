"""Hypershade > Create > Math Utilities > Conversion > Quat To Euler (shadingNode -asUtility quatToEuler): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Conversion/Quat To Euler']}

import maya.cmds as cmds

cmds.loadPlugin("quatNodes", quiet=True)
n = cmds.shadingNode("quatToEuler", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inputQuatW', 'inputRotateOrder']}
