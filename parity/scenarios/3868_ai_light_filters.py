"""Light filters on lights: aiLightBlocker / aiBarndoor / aiGobo / aiLightDecay connected to aiFilters[] of a spotLight and an aiAreaLight (the Attribute Editor's Light Filters add), connections."""

import maya.cmds as cmds

cmds.loadPlugin("mtoa", quiet=True)

import mtoa.utils

cmds.spotLight()
spot = cmds.ls(type="spotLight")[0]
area, tr = mtoa.utils.createLocator("aiAreaLight", asLight=True)
blk = cmds.createNode("aiLightBlocker")
barn = cmds.createNode("aiBarndoor")
gobo = cmds.createNode("aiGobo")
decay = cmds.createNode("aiLightDecay")
cmds.connectAttr(barn + ".message", spot + ".aiFilters[0]")
cmds.connectAttr(gobo + ".message", spot + ".aiFilters[1]")
cmds.connectAttr(blk + ".message", area + ".aiFilters[0]")
cmds.connectAttr(decay + ".message", area + ".aiFilters[1]")
cmds.setAttr(barn + ".barndoorTopLeft", 0.2)
cmds.setAttr(decay + ".useFarAtten", True)
out_spot = cmds.listConnections(spot + ".aiFilters", c=True, p=True)
out_area = cmds.listConnections(area + ".aiFilters", c=True, p=True)
out_mi = [cmds.getAttr(spot + ".aiFilters", mi=True), cmds.getAttr(area + ".aiFilters", mi=True)]
out_blk_parent = cmds.listRelatives(blk, parent=True)
out_values = [cmds.getAttr(barn + ".barndoorTopLeft"), cmds.getAttr(decay + ".useFarAtten")]
