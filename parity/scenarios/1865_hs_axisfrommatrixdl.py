"""Hypershade > Create > Math Linear Utilities > Transformation > Axis From Matrix Double Linear (shadingNode -asUtility axisFromMatrixDL): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Transformation/Axis From Matrix Double Linear']}

import maya.cmds as cmds

n = cmds.shadingNode("axisFromMatrixDL", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input']}
