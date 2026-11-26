"""Hypershade > Create > Rendering/Render Pass (shadingNode renderPass -asRendering)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Rendering/Render Pass']}

import maya.cmds as cmds

n = cmds.shadingNode("renderPass", asRendering=True)
out_n = n
out_type = cmds.nodeType(n)
