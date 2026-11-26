"""Hypershade > Create > Rendering/Render Target (shadingNode renderTarget -asRendering)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Rendering/Render Target']}

import maya.cmds as cmds

n = cmds.shadingNode("renderTarget", asRendering=True)
out_n = n
out_type = cmds.nodeType(n)
