"""Hypershade > Create > General Utilities > 3d Placement (shadingNode -asUtility place3dTexture): a transform node."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/General Utilities/3d Placement']}

import maya.cmds as cmds

n = cmds.shadingNode("place3dTexture", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
