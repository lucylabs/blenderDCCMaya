"""MASH: Distribute Radial with radial offset (0, 2, 0)."""
PARITY = {'dump': ['mash'], 'todo': 'Distribute radial offset (a small tilt Maya applies from radialOffset)'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro", distributionStyle=2)
cmds.setAttr("MASH1_Distribute.radialOffset1", 2.0)
