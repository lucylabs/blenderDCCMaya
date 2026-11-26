"""MASH: Create MASH Network with the Repro output: the ReproMesh holds one cube per point."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
out_count = cmds.polyEvaluate("MASH1_ReproMesh", vertex=True)
