"""MASH: Distribute Linear: 6 points, amplitude (12, 3, -4)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
cmds.setAttr("MASH1_Distribute.pointCount", 6)
cmds.setAttr("MASH1_Distribute.amplitudeX", 12.0)
cmds.setAttr("MASH1_Distribute.amplitudeY", 3.0)
cmds.setAttr("MASH1_Distribute.amplitudeZ", -4.0)
