"""MASH: Visibility node with a Sphere falloff at x = 10 (radius 5): points inside hidden."""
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
fo = cmds.listRelatives(node.addFalloff(), parent=True)[0]
cmds.setAttr(fo + ".translateX", 10)
cmds.setAttr(fo + ".scale", 5, 5, 5)
out_falloff = fo
