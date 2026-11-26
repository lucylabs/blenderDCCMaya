"""MASH: Visibility node, Reverse on, with a falloff at x = 5 (radius 4)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Visibility")
cmds.setAttr("MASH1_Visibility.reverse", True)
fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]
cmds.setAttr(fo + ".translateX", 5)
cmds.setAttr(fo + ".scale", 4, 4, 4)
