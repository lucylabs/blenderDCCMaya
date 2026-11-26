"""MASH: Noise node (defaults) over frames 1, 10."""
PARITY = {'dump': ['mash@1,10'],
 'limit': "MASH's noise function is its own: values can't be reproduced; counts and ids compared"}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.addNode("MASH_Noise")
