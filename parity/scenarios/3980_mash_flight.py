"""MASH: Flight node (defaults) over frames 1, 5."""
PARITY = {'dump': ['mash@1,5'], 'todo': 'Flight node (flocking simulation)'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.addNode("MASH_Flight")
