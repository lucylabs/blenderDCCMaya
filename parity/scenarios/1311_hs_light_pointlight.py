"""Hypershade > Create > Lights > Point Light (shadingNode -asLight pointLight)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Lights/Point Light']}

import maya.cmds as cmds

n = cmds.shadingNode("pointLight", asLight=True)
out_name = n
out_shape = cmds.listRelatives(n, shapes=True)
out_intensity = cmds.getAttr(out_shape[0] + ".intensity")
