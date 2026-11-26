"""Hypershade > Create > Math Utilities > Operation > Quat Slerp (shadingNode -asUtility quatSlerp): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Operation/Quat Slerp']}

import maya.cmds as cmds

cmds.loadPlugin("quatNodes", quiet=True)
n = cmds.shadingNode("quatSlerp", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inputT', 'angleInterpolation', 'input1QuatW']}
