"""MASH: Distribute Mesh > UV Space (meshDistribute mode 10)."""
PARITY = {'dump': ['mash'],
 'limit': "MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the "
          'deterministic channels are compared, the random values differ'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
target = cmds.polyPlane(name="ground", w=10, h=6, sx=4, sy=3)[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.meshDistribute(target, 10)
cmds.setAttr("MASH1_Distribute.pointCount", 12)
