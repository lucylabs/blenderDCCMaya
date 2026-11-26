"""MASH: Explode node on a polySphere (Node.addExplodeMesh)."""
PARITY = {'dump': ['mash'], 'todo': 'Explode node (a mesh broken into its faces)'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

ball = cmds.polySphere(name="ball", sx=8, sy=6)[0]
cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
node = net.addNode("MASH_Explode")
node.addExplodeMesh(ball)
