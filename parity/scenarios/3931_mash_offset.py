"""MASH: Offset node: position (1, 2, 3), rotation (10, 20, 30), scale (0.5, 0.5, 0.5)."""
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
cmds.setAttr("MASH1_Offset.positionOffsetX", 1.0)
cmds.setAttr("MASH1_Offset.positionOffsetY", 2.0)
cmds.setAttr("MASH1_Offset.positionOffsetZ", 3.0)
cmds.setAttr("MASH1_Offset.rotateOffsetX", 10.0)
cmds.setAttr("MASH1_Offset.rotateOffsetY", 20.0)
cmds.setAttr("MASH1_Offset.rotateOffsetZ", 30.0)
cmds.setAttr("MASH1_Offset.scaleOffset0", 0.5)
cmds.setAttr("MASH1_Offset.scaleOffset1", 0.5)
cmds.setAttr("MASH1_Offset.scaleOffset2", 0.5)
