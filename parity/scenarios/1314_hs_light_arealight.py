"""Hypershade > Create > Lights > Area Light (shadingNode -asLight areaLight)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Hypershade/Create/Lights/Area Light']}

import maya.cmds as cmds

n = cmds.shadingNode("areaLight", asLight=True)
out_name = n
out_shape = cmds.listRelatives(n, shapes=True)
out_intensity = cmds.getAttr(out_shape[0] + ".intensity")
