"""Hypershade > Create > Color Utilities/Color Profile (shadingNode colorProfile -asUtility)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Color Utilities/Color Profile']}

import maya.cmds as cmds

n = cmds.shadingNode("colorProfile", asUtility=True)
out_n = n
out_type = cmds.nodeType(n)
