"""MASH: Trails node (defaults) after a keyed Offset: frames 1, 5, 10."""
PARITY = {'dump': ['mash@1,5,10'], 'todo': 'Trails node (trail curves / meshes)'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Repro")
net.addNode("MASH_Offset")
cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=1, v=0)
cmds.setKeyframe("MASH1_Offset", at="positionOffsetY", t=10, v=10)
net.addNode("MASH_Trails")
out_nodes = sorted(cmds.ls(type="MASH_Trails"))
