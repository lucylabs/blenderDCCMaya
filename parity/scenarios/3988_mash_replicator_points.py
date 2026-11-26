"""MASH: Replicator node: 2 replicants, rotate points (0, 15, 0), scale points (0.5, 0, 0)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.addNode("MASH_Replicator")
cmds.setAttr("MASH1_Replicator.replicants", 2)
cmds.setAttr("MASH1_Replicator.rotatePointsY", 15.0)
cmds.setAttr("MASH1_Replicator.scalePointsX", 0.5)
