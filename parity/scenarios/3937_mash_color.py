"""MASH: Color node: colour (1, 0.2, 0) on a Repro network."""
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
cmds.setAttr("MASH1_Color.colorR", 1.0)
cmds.setAttr("MASH1_Color.colorG", 0.2)
cmds.setAttr("MASH1_Color.colorB", 0.0)
