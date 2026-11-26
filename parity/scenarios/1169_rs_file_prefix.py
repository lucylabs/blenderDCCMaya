"""Render Settings: file name prefix 'shot010/beauty'."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Render/Render Settings...']}

import maya.cmds as cmds

cmds.setAttr("defaultRenderGlobals.imageFilePrefix", "shot010/beauty", type="string")
out_prefix = cmds.getAttr("defaultRenderGlobals.imageFilePrefix")
