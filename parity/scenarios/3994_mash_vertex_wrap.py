"""MASH: Distribute Mesh > Vertex with more points (12) than the cube's 8 vertices."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
target = cmds.polyCube(name="ground", w=4, h=4, d=4)[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.meshDistribute(target, 2)
cmds.setAttr("MASH1_Distribute.pointCount", 12)
