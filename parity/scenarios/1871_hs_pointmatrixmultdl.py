"""Hypershade > Create > Math Linear Utilities > Transformation > Point Matrix Multiply Double Linear (shadingNode -asUtility pointMatrixMultDL): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Linear Utilities/Transformation/Point Matrix Multiply Double Linear']}

import maya.cmds as cmds

n = cmds.shadingNode("pointMatrixMultDL", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inPoint', 'inMatrix']}
