"""MASH: Strength node (position strength 0.5) after an Offset (Y 4)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.addNode("MASH_Offset")
cmds.setAttr("MASH1_Offset.positionOffsetY", 4.0)
net.addNode("MASH_Strength")
cmds.setAttr("MASH1_Strength.positionStrength0", 0.5)
cmds.setAttr("MASH1_Strength.positionStrength1", 0.5)
cmds.setAttr("MASH1_Strength.positionStrength2", 0.5)
