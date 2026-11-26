"""MASH: Network.rename('Rows'): every node of the network renamed with the new prefix."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.rename("Rows")
out_nodes = sorted(cmds.ls(type=("MASH_Waiter", "MASH_Distribute", "MASH_Repro")))
