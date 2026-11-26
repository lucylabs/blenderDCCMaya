"""Maya ASCII: Arnold render options with changed samples, an AOV and the exr driver, saved and read back."""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

import mtoa.core
import mtoa.aovs

mtoa.core.createOptions()
cmds.setAttr("defaultArnoldRenderOptions.AASamples", 6)
cmds.setAttr("defaultArnoldRenderOptions.GIDiffuseDepth", 3)
cmds.setAttr("defaultArnoldDriver.halfPrecision", True)
mtoa.aovs.AOVInterface().addAOV("diffuse")
cmds.polyCube(n="box")
out_aovs = cmds.ls(type="aiAOV")
