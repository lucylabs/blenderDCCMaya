"""Hypershade > Create > General Utilities > 2d Placement (shadingNode -asUtility place2dTexture): node name, type and default values."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/General Utilities/2d Placement']}

import maya.cmds as cmds

n = cmds.shadingNode("place2dTexture", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['repeatUV', 'coverage', 'rotateFrame']}
