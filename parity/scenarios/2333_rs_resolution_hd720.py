"""Render Settings > Image Size preset HD 720 (defaultResolution width 1280, height 720, aspect)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Render Settings/Common/Image Size']}

import maya.cmds as cmds

cmds.polyCube(n="box")
cmds.setAttr("defaultResolution.width", 1280)
cmds.setAttr("defaultResolution.height", 720)
cmds.setAttr("defaultResolution.deviceAspectRatio", 1280.0 / 720.0)
out_r = [cmds.getAttr("defaultResolution." + k) for k in ("width", "height")]
out_a = round(cmds.getAttr("defaultResolution.deviceAspectRatio"), 4)
