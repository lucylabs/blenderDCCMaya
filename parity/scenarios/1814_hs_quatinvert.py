"""Hypershade > Create > Math Utilities > Operation > Quat Invert (shadingNode -asUtility quatInvert): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Operation/Quat Invert']}

import maya.cmds as cmds

cmds.loadPlugin("quatNodes", quiet=True)
n = cmds.shadingNode("quatInvert", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inputQuatX', 'inputQuatW']}
