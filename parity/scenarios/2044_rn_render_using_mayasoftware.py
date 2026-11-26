"""Render > Render Using > Maya Software (defaultRenderGlobals.currentRenderer mayaSoftware)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Render/Render Using/Maya Software']}

import maya.cmds as cmds

cmds.setAttr("defaultRenderGlobals.currentRenderer", "mayaSoftware", type="string")
out_r = cmds.getAttr("defaultRenderGlobals.currentRenderer")
