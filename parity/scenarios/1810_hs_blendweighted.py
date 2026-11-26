"""Hypershade > Create > Math Utilities > Operation > Blend Weighted (shadingNode -asUtility blendWeighted): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Operation/Blend Weighted']}

import maya.cmds as cmds

n = cmds.shadingNode("blendWeighted", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
