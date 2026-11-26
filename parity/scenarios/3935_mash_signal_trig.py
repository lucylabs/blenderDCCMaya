"""MASH: Signal node, Trigonometry, position Y amplitude 5, frames 1, 5, 10."""
PARITY = {'dump': ['mash@1,5,10']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Signal")
cmds.setAttr("MASH1_Signal.signalType", 4)
