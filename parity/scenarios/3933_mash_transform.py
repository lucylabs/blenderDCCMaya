"""MASH: Transform node: position (0, 3, 0), rotation (0, 45, 0), scale (2, 1, 1)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Transform")
cmds.setAttr("MASH1_Transform.positionAmount1", 3.0)
cmds.setAttr("MASH1_Transform.rotationAmount1", 45.0)
cmds.setAttr("MASH1_Transform.scaleAmount0", 2.0)
