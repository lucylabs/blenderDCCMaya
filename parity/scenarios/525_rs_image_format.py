"""Render Settings: image format PNG (32) then JPEG (8), and the imfPluginKey string."""
PARITY = {"issues": [101], "tol": {}}

import maya.cmds as cmds

out_default = [cmds.getAttr("defaultRenderGlobals.imageFormat"), cmds.getAttr("defaultRenderGlobals.imfPluginKey")]
cmds.setAttr("defaultRenderGlobals.imageFormat", 32)
out_png = cmds.getAttr("defaultRenderGlobals.imageFormat")
cmds.setAttr("defaultRenderGlobals.imageFormat", 8)
out_jpg = cmds.getAttr("defaultRenderGlobals.imageFormat")
