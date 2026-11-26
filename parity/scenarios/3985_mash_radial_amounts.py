"""MASH: Distribute Radial with Rotate (30, 0, 0) and Scale (1, 1, 1) amounts."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro", distributionStyle=2)
cmds.setAttr("MASH1_Distribute.rotateX", 30.0)
cmds.setAttr("MASH1_Distribute.scaleX", 1.0)
cmds.setAttr("MASH1_Distribute.scaleY", 1.0)
cmds.setAttr("MASH1_Distribute.scaleZ", 1.0)
