"""MASH: Offset (Y 5) with a Sphere falloff: inner radius 0, invert on, at x = 10 scale 6."""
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
cmds.setAttr("MASH1_Offset.positionOffsetY", 5.0)
fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]
cmds.setAttr(fo + ".translateX", 10)
cmds.setAttr(fo + ".scale", 6, 6, 6)
cmds.setAttr(fo + ".innerRadius", 0.0)
cmds.setAttr(fo + ".invertFalloff", True)
