"""Hypershade > Create > Math Utilities > Transformation > Rotation From Matrix (shadingNode -asUtility rotationFromMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Rotation From Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("rotationFromMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
