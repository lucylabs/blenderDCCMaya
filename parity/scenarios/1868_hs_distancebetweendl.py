"""Hypershade > Create > Math Linear Utilities > Transformation > Distance Between Double Linear (shadingNode -asUtility distanceBetweenDL): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Transformation/Distance Between Double Linear']}

import maya.cmds as cmds

n = cmds.shadingNode("distanceBetweenDL", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['point1', 'point2']}
