"""Hypershade > Create > Math Utilities > Operation > Angle Between (shadingNode -asUtility angleBetween): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Operation/Angle Between']}

import maya.cmds as cmds

n = cmds.shadingNode("angleBetween", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['vector1', 'vector2']}
