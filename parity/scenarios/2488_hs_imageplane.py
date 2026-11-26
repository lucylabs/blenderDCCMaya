"""Hypershade > Create > Image Plane (shadingNode imagePlane -asUtility)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Image Plane']}

import maya.cmds as cmds

n = cmds.shadingNode("imagePlane", asUtility=True)
out_n = n
out_type = cmds.nodeType(n)
out_p = cmds.listRelatives(n, parent=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
