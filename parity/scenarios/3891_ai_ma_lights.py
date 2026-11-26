"""Maya ASCII: aiAreaLight and aiSkyDomeLight (with values) and a spotLight with Arnold attributes, saved and read back."""
PARITY = {'import': ['ma'], 'reexport': ['ma']}

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

import mtoa.utils

shape, tr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
cmds.setAttr(tr + ".translate", 1, 4, 2)
cmds.setAttr(shape + ".intensity", 3.0)
cmds.setAttr(shape + ".aiExposure", 2.0)
dome, dtr = mtoa.utils.createLocator("aiSkyDomeLight", asLight=True)
cmds.setAttr(dome + ".intensity", 0.5)
spot = cmds.spotLight()
cmds.setAttr(spot + ".aiExposure", 1.0)
out_lights = sorted(cmds.ls(type=["aiAreaLight", "aiSkyDomeLight", "spotLight"]))
