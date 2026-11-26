"""MASH: Time node: Time Offset 5 on a network of an animated cube (frame per point), frames 1, 10."""
PARITY = {'dump': ['mash@1,10']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
cmds.setKeyframe(cube, at="ty", t=1, v=0)
cmds.setKeyframe(cube, at="ty", t=10, v=5)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Time")
cmds.setAttr("MASH1_Time.timeOffset", 5)
