"""Hypershade > Create > Scalar Utilities > Surface Info (shadingNode -asUtility surfaceInfo): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Scalar Utilities/Surface Info']}

import maya.cmds as cmds

n = cmds.shadingNode("surfaceInfo", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
