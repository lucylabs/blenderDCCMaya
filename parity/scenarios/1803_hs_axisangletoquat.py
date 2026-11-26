"""Hypershade > Create > Math Utilities > Conversion > Axis Angle To Quat (shadingNode -asUtility axisAngleToQuat): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Conversion/Axis Angle To Quat']}

import maya.cmds as cmds

cmds.loadPlugin("quatNodes", quiet=True)
n = cmds.shadingNode("axisAngleToQuat", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inputAxis', 'inputAngle']}
