"""MASH: Python node with its default script (y = point index)."""
PARITY = {'dump': ['mash'], 'todo': "Python node: run the node's openMASH script (MASHData) on the point arrays"}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Python")
out_node = node.name
