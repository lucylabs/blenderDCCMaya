"""Hypershade > Create > Math Utilities/Rounding/Sampler (shadingNode sampler -asUtility)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Rounding/Sampler']}

import maya.cmds as cmds

n = cmds.shadingNode("sampler", asUtility=True)
out_n = n
out_type = cmds.nodeType(n)
