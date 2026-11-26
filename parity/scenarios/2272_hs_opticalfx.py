"""Hypershade > Create > Glow/Optical FX (shadingNode opticalFX -asUtility)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Glow/Optical FX']}

import maya.cmds as cmds

n = cmds.shadingNode("opticalFX", asUtility=True)
out_n = n
out_type = cmds.nodeType(n)
