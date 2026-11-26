"""Hypershade > Create > Math Utilities > Transformation > Row From Matrix (shadingNode -asUtility rowFromMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Row From Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("rowFromMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input', 'matrix']}
