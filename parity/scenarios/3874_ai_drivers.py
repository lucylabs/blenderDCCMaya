"""Render Settings > Common / AOVs driver options: defaultArnoldDriver aiTranslator exr / tif / png, exrCompression, halfPrecision, mergeAOVs, tiled, multipart; defaultArnoldFilter aiTranslator / width; defaultArnoldDisplayDriver."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

import mtoa.core

mtoa.core.createOptions()
d = "defaultArnoldDriver"
cmds.setAttr(d + ".aiTranslator", "exr", type="string")
cmds.setAttr(d + ".exrCompression", 3)
cmds.setAttr(d + ".halfPrecision", True)
cmds.setAttr(d + ".mergeAOVs", True)
cmds.setAttr(d + ".exrTiled", False)
cmds.setAttr(d + ".multipart", True)
cmds.setAttr("defaultArnoldFilter.aiTranslator", "blackman_harris", type="string")
cmds.setAttr("defaultArnoldFilter.width", 2.5)
out_driver = {a: cmds.getAttr(d + "." + a) for a in ("aiTranslator", "exrCompression", "halfPrecision",
                                                       "mergeAOVs", "exrTiled", "multipart", "outputMode",
                                                       "colorManagement", "prefix")}
out_filter = [cmds.getAttr("defaultArnoldFilter.aiTranslator"), cmds.getAttr("defaultArnoldFilter.width")]
cmds.setAttr(d + ".aiTranslator", "png", type="string")
out_png = [cmds.getAttr(d + ".aiTranslator"), cmds.getAttr(d + ".pngFormat")]
out_display = [cmds.getAttr("defaultArnoldDisplayDriver.aiTranslator"),
               cmds.getAttr("defaultArnoldDisplayDriver.outputMode")]
