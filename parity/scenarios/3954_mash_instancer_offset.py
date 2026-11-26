"""MASH: Instancer network with an Offset node (position Y 2, rotation Z 30)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Instancer")
node = net.addNode("MASH_Offset")
cmds.setAttr("MASH1_Offset.positionOffsetY", 2.0)
cmds.setAttr("MASH1_Offset.rotateOffsetZ", 30.0)
