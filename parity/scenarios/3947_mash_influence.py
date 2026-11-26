"""MASH: Influence node with two locator guides."""
PARITY = {'dump': ['mash'], 'todo': 'Influence node (guide rotation / scale blend by distance)'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Influence")
guides = [cmds.listConnections("MASH1_Influence.guideMatrices[0]")[0]]
cmds.xform(guides[0], t=(5, 3, 0))
g = cmds.spaceLocator(name="guide2")[0]
cmds.xform(g, t=(15, -2, 2), ro=(0, 30, 0))
cmds.connectAttr(g + ".worldMatrix[0]", "MASH1_Influence.guideMatrices[1]")
out_guides = guides
