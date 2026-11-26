"""Hypershade > Create > Math Linear Utilities > Transformation > Column From Matrix Double Linear (shadingNode -asUtility columnFromMatrixDL): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Transformation/Column From Matrix Double Linear']}

import maya.cmds as cmds

n = cmds.shadingNode("columnFromMatrixDL", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['input', 'matrix']}
