"""Hypershade > Create > Math Utilities > Transformation > Hold Matrix (shadingNode -asUtility holdMatrix): node name, type and default values."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Math Utilities/Transformation/Hold Matrix']}

import maya.cmds as cmds

n = cmds.shadingNode("holdMatrix", asUtility=True)
out_name = n
out_type = cmds.nodeType(n)
out_attrs = {a: cmds.getAttr(n + "." + a) for a in ['inMatrix']}
