"""MASH: World node (defaults) on a Grid network."""
PARITY = {'dump': ['mash'], 'todo': 'World node (ecosystem placement)'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro", distributionStyle=6)
net.addNode("MASH_World")
