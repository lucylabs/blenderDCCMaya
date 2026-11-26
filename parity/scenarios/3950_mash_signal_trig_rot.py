"""MASH: Signal Trigonometry on rotation Y (90) and scale, time scale 2: frames 1, 7."""
PARITY = {'dump': ['mash@1,7']}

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
cmds.setAttr("MASH1_Signal.positionY", 0.0)
cmds.setAttr("MASH1_Signal.rotationY", 90.0)
cmds.setAttr("MASH1_Signal.scaleX", 1.0)
cmds.setAttr("MASH1_Signal.timeScale", 2.0)
