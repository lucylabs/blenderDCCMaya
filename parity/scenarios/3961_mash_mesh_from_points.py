"""MASH: MASH > Utilities > Create Mesh from MASH Points (createMeshFromPoints -waiter MASH1)."""
PARITY = {'dump': ['mash'], 'menu': 'MASH/Utilities/Create Mesh from MASH Points'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro", distributionStyle=6)
out_mesh = cmds.createMeshFromPoints(waiter="MASH1")
