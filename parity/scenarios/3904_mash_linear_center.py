"""MASH: Distribute Linear: Center Distribution on, 7 points."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
cmds.setAttr("MASH1_Distribute.pointCount", 7)
cmds.setAttr("MASH1_Distribute.centerLinearDistribution", True)
