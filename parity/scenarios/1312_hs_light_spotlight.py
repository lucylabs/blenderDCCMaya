"""Hypershade > Create > Lights > Spot Light (shadingNode -asLight spotLight)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Lights/Spot Light']}

import maya.cmds as cmds

n = cmds.shadingNode("spotLight", asLight=True)
out_name = n
out_shape = cmds.listRelatives(n, shapes=True)
out_intensity = cmds.getAttr(out_shape[0] + ".intensity")
