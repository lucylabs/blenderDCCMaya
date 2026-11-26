"""MASH: Offset node (scale 1) with a Cube falloff."""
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
cmds.setAttr("MASH1_Offset.scaleOffset0", 1.0)
cmds.setAttr("MASH1_Offset.scaleOffset1", 1.0)
cmds.setAttr("MASH1_Offset.scaleOffset2", 1.0)
fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]
cmds.setAttr(fo + ".falloffShape", 2)
cmds.setAttr(fo + ".translateX", 6)
cmds.setAttr(fo + ".scale", 4, 4, 4)
