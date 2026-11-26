"""MASH: Delay node (time step 4, offset 2) after a keyed Offset: frames 5, 10."""
PARITY = {'dump': ['mash@5,10']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.addNode("MASH_Offset")
cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=1, v=0)
cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=10, v=10)
net.addNode("MASH_Delay")
cmds.setAttr("MASH1_Delay.timeStep", 4.0)
cmds.setAttr("MASH1_Delay.offset", 2.0)
