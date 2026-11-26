"""Hypershade > Create > Math Linear Utilities > Operation > Angle Between Double Linear (shadingNode -asUtility angleBetweenDL): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Operation/Angle Between Double Linear']}

import maya.cmds as cmds

n = cmds.shadingNode("angleBetweenDL", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['vector1', 'vector2']}
