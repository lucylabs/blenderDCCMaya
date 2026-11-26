"""MASH: Distribute Grid: 4 x 3 x 2, amplitudes (6, 4, 2)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro", distributionStyle=6)
cmds.setAttr("MASH1_Distribute.gridx", 4)
cmds.setAttr("MASH1_Distribute.gridy", 3)
cmds.setAttr("MASH1_Distribute.gridz", 2)
cmds.setAttr("MASH1_Distribute.gridAmplitudeX", 6.0)
cmds.setAttr("MASH1_Distribute.gridAmplitudeY", 4.0)
cmds.setAttr("MASH1_Distribute.gridAmplitudeZ", 2.0)
