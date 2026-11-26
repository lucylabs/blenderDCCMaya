"""MASH: Distribute Mesh > Random Face Centre (meshDistribute mode 5)."""
PARITY = {'dump': ['mash'],
 'limit': "MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the "
          'deterministic channels are compared, the random values differ'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
target = cmds.polySphere(name="ground", sx=8, sy=6, r=5)[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.meshDistribute(target, 5)
cmds.setAttr("MASH1_Distribute.pointCount", 12)
