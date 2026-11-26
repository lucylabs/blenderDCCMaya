"""Render Settings > Environment > Atmosphere aiFog / aiAtmosphereVolume (-> defaultArnoldRenderOptions.atmosphere), aiImagerExposure / aiImagerTonemap on imagers[1] / [2]."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

import mtoa.core

mtoa.core.createOptions()
fog = cmds.createNode("aiAtmosphereVolume")
cmds.setAttr(fog + ".density", 0.05)
cmds.connectAttr(fog + ".message", "defaultArnoldRenderOptions.atmosphere", force=True)
exp = cmds.createNode("aiImagerExposure")
tone = cmds.createNode("aiImagerTonemap")
cmds.setAttr(exp + ".exposure", 1.5)
cmds.connectAttr(exp + ".message", "defaultArnoldRenderOptions.imagers[1]")
cmds.connectAttr(tone + ".message", "defaultArnoldRenderOptions.imagers[2]")
out_opts = sorted(cmds.listConnections("defaultArnoldRenderOptions", c=True, p=True, s=True, d=False))
out_imagers = cmds.getAttr("defaultArnoldRenderOptions.imagers", mi=True)
out_values = [cmds.getAttr(fog + ".density"), cmds.getAttr(exp + ".exposure"), cmds.getAttr(tone + ".mode")]
