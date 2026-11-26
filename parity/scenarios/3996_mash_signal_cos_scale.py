"""MASH: Signal Trigonometry, cosine on X, signal scale 2, step 50: frames 1, 4."""
PARITY = {'dump': ['mash@1,4']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.addNode("MASH_Signal")
cmds.setAttr("MASH1_Signal.signalType", 4)
cmds.setAttr("MASH1_Signal.trigonometryModeX", 2)
cmds.setAttr("MASH1_Signal.signalScale", 2.0)
cmds.setAttr("MASH1_Signal.stepAmount", 50.0)
