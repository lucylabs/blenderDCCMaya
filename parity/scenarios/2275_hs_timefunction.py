"""Hypershade > Create > Math Utilities/Conversion/Time Function (shadingNode timeFunction -asUtility)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Conversion/Time Function']}

import maya.cmds as cmds

n = cmds.shadingNode("timeFunction", asUtility=True)
out_n = n
out_type = cmds.nodeType(n)
