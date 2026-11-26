"""MASH: Orient node, Aim at Target (0, 10, 0)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Orient")
cmds.setAttr("MASH1_Orient.orientMode", 2)
cmds.setAttr("MASH1_Orient.targetInput1", 10.0)
