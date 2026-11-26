"""Hypershade > Create > Lights > Directional Light (shadingNode -asLight directionalLight)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Lights/Directional Light']}

import maya.cmds as cmds

n = cmds.shadingNode("directionalLight", asLight=True)
out_name = n
out_shape = cmds.listRelatives(n, shapes=True)
out_intensity = cmds.getAttr(out_shape[0] + ".intensity")
