"""MASH: Two networks on one cube (MASH1 Linear, MASH2 Grid), second network named by Maya."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
cmds.select(cube)
net2 = mapi.Network()
net2.createNetwork(name="MASH1", distributionStyle=6)
out_waiters = sorted(cmds.ls(type="MASH_Waiter"))
out_names = [net2.waiter, net2.distribute, net2.instancer]
