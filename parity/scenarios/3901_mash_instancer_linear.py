"""MASH: Create MASH Network with the Instancer output (MASH.api geometry='Instancer')."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Instancer")
out_nodes = sorted(cmds.ls(type=("MASH_Waiter", "MASH_Distribute", "instancer")))
