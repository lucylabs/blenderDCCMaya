"""MASH: Delete a network's waiter: Maya deletes the network's nodes and its Repro mesh."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.addNode("MASH_Offset")
cmds.delete("MASH1")
out_left = sorted(cmds.ls(type=("MASH_Waiter", "MASH_Distribute", "MASH_Offset", "MASH_Repro")))
out_mesh = cmds.objExists("MASH1_ReproMesh")
