"""Hypershade > Create > Lights > Ambient Light (shadingNode -asLight ambientLight)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Hypershade/Create/Lights/Ambient Light']}

import maya.cmds as cmds

n = cmds.shadingNode("ambientLight", asLight=True)
out_name = n
out_shape = cmds.listRelatives(n, shapes=True)
out_i = cmds.getAttr(out_shape[0] + ".intensity")
out_amb = cmds.getAttr(out_shape[0] + ".ambientShade")
