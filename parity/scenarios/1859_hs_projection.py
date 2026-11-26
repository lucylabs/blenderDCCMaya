"""Hypershade > Create > General Utilities > Projection (shadingNode -asUtility projection): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/General Utilities/Projection']}

import maya.cmds as cmds

n = cmds.shadingNode("projection", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['alphaGain', 'wrap']}
