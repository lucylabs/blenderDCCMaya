"""MASH: ID node Cycle mode, 3 ids, frames 1, 2, 5."""
PARITY = {'dump': ['mash@1,2,5'],
 'limit': "the ID node's Cycle mode picks ids from MASH's random stream: MASH's random streams (its own "
          "seeded generator) can't be reproduced: counts, ids and the deterministic channels are compared, "
          'the random values differ'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

a = cmds.polyCube(name="box")[0]
b = cmds.polySphere(name="ball", r=0.5)[0]
c = cmds.polyCone(name="cone")[0]
cmds.select(a, b, c)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
cmds.setAttr("MASH1_Distribute.pointCount", 10)
cmds.setAttr("MASH1_ID.idtype", 4)
