"""MASH: Color node (red) with a Sphere falloff at x = 20, scale 9."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Color")
cmds.setAttr("MASH1_Color.colorG", 0.0)
cmds.setAttr("MASH1_Color.colorB", 0.0)
fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]
cmds.setAttr(fo + ".translateX", 20)
cmds.setAttr(fo + ".scale", 9, 9, 9)
