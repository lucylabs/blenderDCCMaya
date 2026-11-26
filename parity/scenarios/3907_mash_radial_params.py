"""MASH: Distribute Radial: 7 points, radius 6, angle 180."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro", distributionStyle=2)
cmds.setAttr("MASH1_Distribute.pointCount", 7)
cmds.setAttr("MASH1_Distribute.radialRadius", 6.0)
cmds.setAttr("MASH1_Distribute.radialAngle", 180.0)
