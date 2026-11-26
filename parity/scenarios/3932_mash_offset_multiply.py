"""MASH: Offset node, Multiply mode: position (2, 1, 1) on a Linear network."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Offset")
cmds.setAttr("MASH1_Offset.offsetType", 2)
cmds.setAttr("MASH1_Offset.positionOffsetX", 2.0)
cmds.setAttr("MASH1_Offset.positionOffsetY", 1.0)
cmds.setAttr("MASH1_Offset.positionOffsetZ", 1.0)
