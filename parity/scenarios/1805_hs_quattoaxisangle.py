"""Hypershade > Create > Math Utilities > Conversion > Quat To Axis Angle (shadingNode -asUtility quatToAxisAngle): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Conversion/Quat To Axis Angle']}

import maya.cmds as cmds

cmds.loadPlugin("quatNodes", quiet=True)
n = cmds.shadingNode("quatToAxisAngle", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inputQuatX', 'inputQuatW']}
