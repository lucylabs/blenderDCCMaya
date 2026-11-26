"""MASH: Distribute Volume (distributionStyle 9), Sphere shape, 30 points."""
PARITY = {'dump': ['mash'],
 'limit': "MASH's random streams (its own seeded generator) can't be reproduced: counts, ids and the "
          'deterministic channels are compared, the random values differ'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro", distributionStyle=9)
cmds.setAttr("MASH1_Distribute.pointCount", 30)
