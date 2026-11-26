"""Hypershade > Create > Scalar Utilities > Frame Cache (shadingNode -asUtility frameCache): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Scalar Utilities/Frame Cache']}

import maya.cmds as cmds

n = cmds.shadingNode("frameCache", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['varyTime', 'stream']}
