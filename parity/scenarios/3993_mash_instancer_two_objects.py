"""MASH: Instancer network of two objects (ID node: object index 0, 1, 0, 1 ...)."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

a = cmds.polyCube(name="box")[0]
b = cmds.polySphere(name="ball", r=0.5)[0]
cmds.select(a, b)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Instancer")
cmds.setAttr("MASH1_Distribute.pointCount", 6)
