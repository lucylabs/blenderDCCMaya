"""Render Settings: image size 1280 x 720 (defaultResolution width / height / aspect)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Render/Render Settings...']}

import maya.cmds as cmds

cmds.setAttr("defaultResolution.width", 1280)
cmds.setAttr("defaultResolution.height", 720)
cmds.setAttr("defaultResolution.deviceAspectRatio", 1280.0 / 720.0)
out_wh = [cmds.getAttr("defaultResolution.width"), cmds.getAttr("defaultResolution.height")]
out_par = cmds.getAttr("defaultResolution.pixelAspect")
