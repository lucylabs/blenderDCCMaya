"""MASH: Delay node after a keyed Offset (Y 0 -> 10, frames 1 -> 10): frames 1, 5, 10, 15."""
PARITY = {'dump': ['mash@1,5,10,15']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Offset")
cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=1, v=0)
cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=10, v=10)
node2 = net.addNode("MASH_Delay")
