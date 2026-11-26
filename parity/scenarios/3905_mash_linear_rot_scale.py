"""MASH: Distribute Linear with Rotate (0, 90, 45) and Scale (1, 2, 0) amounts."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
cmds.setAttr("MASH1_Distribute.pointCount", 5)
cmds.setAttr("MASH1_Distribute.rotateX", 0.0)
cmds.setAttr("MASH1_Distribute.rotateY", 90.0)
cmds.setAttr("MASH1_Distribute.rotateZ", 45.0)
cmds.setAttr("MASH1_Distribute.scaleX", 1.0)
cmds.setAttr("MASH1_Distribute.scaleY", 2.0)
cmds.setAttr("MASH1_Distribute.scaleZ", 0.0)
