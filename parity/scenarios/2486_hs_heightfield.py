"""Hypershade > Create > General Utilities/Height Field (shadingNode heightField -asUtility)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/General Utilities/Height Field']}

import maya.cmds as cmds

n = cmds.shadingNode("heightField", asUtility=True)
out_n = n
out_type = cmds.nodeType(n)
out_p = cmds.listRelatives(n, parent=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
