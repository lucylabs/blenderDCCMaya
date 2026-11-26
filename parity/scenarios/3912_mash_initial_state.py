"""MASH: Distribute Initial State (distributionStyle 7): three locators' world matrices."""
PARITY = {'dump': ['mash']}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro", distributionStyle=7)
locs = []
for i, (p, r, s) in enumerate((((1, 2, 3), (0, 45, 0), (1, 1, 1)), ((-4, 0, 2), (30, 0, 10), (2, 2, 2)),
                               ((0, 5, -6), (0, 0, 90), (1, 0.5, 1)))):
    loc = cmds.spaceLocator(name="mashLoc%d" % (i + 1))[0]
    cmds.xform(loc, t=p, ro=r, s=s)
    cmds.connectAttr(loc + ".worldMatrix[0]", "MASH1_Distribute.initialStateMatrix[%d]" % i)
    locs.append(loc)
