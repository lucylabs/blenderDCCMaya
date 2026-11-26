"""MASH: Strength node after an Offset (Y 4): strength 0.5 on position."""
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
cmds.setAttr("MASH1_Offset.positionOffsetY", 4.0)
node2 = net.addNode("MASH_Strength")
out_node = node2.name
