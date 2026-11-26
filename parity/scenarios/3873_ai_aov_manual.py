"""An AOV made by script: createNode aiAOV -n aiAOV_emission, name / type / enabled, outputs[0].driver / filter and aovList connections by hand, light-group and denoise flags, custom shader AOV via aiWriteColor."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

import mtoa.core

mtoa.core.createOptions()
aov = cmds.createNode("aiAOV", n="aiAOV_emission")
cmds.setAttr(aov + ".name", "emission", type="string")
cmds.setAttr(aov + ".type", 5)
cmds.connectAttr("defaultArnoldDriver.message", aov + ".outputs[0].driver")
cmds.connectAttr("defaultArnoldFilter.message", aov + ".outputs[0].filter")
cmds.connectAttr(aov + ".message", "defaultArnoldRenderOptions.aovList[0]", nextAvailable=True)
cmds.setAttr(aov + ".lightGroups", True)
cmds.setAttr(aov + ".denoise", True)
out_values = {a: cmds.getAttr(aov + "." + a) for a in ("name", "type", "enabled", "lightGroups", "denoise",
                                                         "globalAov", "lightPathExpression")}
out_conns = cmds.listConnections(aov, c=True, p=True)
w = cmds.shadingNode("aiWriteColor", asUtility=True)
cmds.setAttr(w + ".aovName", "my_color", type="string")
out_write = [cmds.getAttr(w + ".aovName"), cmds.getAttr(w + ".blend")]
