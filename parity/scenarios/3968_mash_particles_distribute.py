"""MASH: MASH > Utilities > Use nParticles to distribute MASH points (MASHnNetworkConnect)."""
PARITY = {'dump': ['mash'],
 'menu': 'MASH/Utilities/Use nParticles to distribute MASH points',
 'todo': 'MASH <-> nParticles'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
cmds.select("MASH1")
mel.eval("ConnectMashToParticles")
out_nodes = sorted(cmds.ls(type=("nParticle", "MASH_Waiter")))
