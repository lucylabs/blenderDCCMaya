"""MASH: Distribute Spherical: 40 points, radius 8, angles (180, 360)."""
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
net.createNetwork(name="MASH1", geometry="Repro", distributionStyle=3)
cmds.setAttr("MASH1_Distribute.pointCount", 40)
cmds.setAttr("MASH1_Distribute.radialRadius", 8.0)
cmds.setAttr("MASH1_Distribute.sphericalAngleX", 180.0)
