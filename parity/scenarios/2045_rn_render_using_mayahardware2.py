"""Render > Render Using > Maya Hardware 2.0 (defaultRenderGlobals.currentRenderer mayaHardware2)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Render/Render Using/Maya Hardware 2.0']}

import maya.cmds as cmds

cmds.setAttr("defaultRenderGlobals.currentRenderer", "mayaHardware2", type="string")
out_r = cmds.getAttr("defaultRenderGlobals.currentRenderer")
