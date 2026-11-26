"""MASH: Orient node defaults (Aim at Target, target at the origin) after a keyed Offset: frames 2, 6."""
PARITY = {'dump': ['mash@2,6']}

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
net.addNode("MASH_Orient")
