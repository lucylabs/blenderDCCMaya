"""Hypershade > Create > Math Linear Utilities > Transformation > Translation From Matrix Double Linear (shadingNode -asUtility translationFromMatrixDL): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Transformation/Translation From Matrix Double Linear']}

import maya.cmds as cmds

n = cmds.shadingNode("translationFromMatrixDL", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
