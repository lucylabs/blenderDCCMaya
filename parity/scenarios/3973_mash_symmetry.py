"""MASH: Symmetry node (defaults) on a Linear network."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
cmds.setAttr("MASH1_Distribute.amplitudeY", 5.0)
net.addNode("MASH_Symmetry")
