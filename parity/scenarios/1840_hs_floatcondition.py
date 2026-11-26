"""Hypershade > Create > Scalar Utilities > Float Condition (shadingNode -asUtility floatCondition): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Scalar Utilities/Float Condition']}

import maya.cmds as cmds

cmds.loadPlugin("lookdevKit", quiet=True)
n = cmds.shadingNode("floatCondition", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['floatA', 'floatB', 'condition']}
