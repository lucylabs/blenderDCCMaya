"""MASH: Transform node (position Y 4) with a Sphere falloff at x = 0, scale 8."""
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
cmds.setAttr("MASH1_Transform.positionAmount1", 4.0)
fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]
cmds.setAttr(fo + ".scale", 8, 8, 8)
