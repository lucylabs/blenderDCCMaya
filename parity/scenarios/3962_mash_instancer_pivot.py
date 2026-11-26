"""MASH: MASH > Utilities > Create Instancer Pivot on an Instancer network."""
PARITY = {'dump': ['mash'], 'menu': 'MASH/Utilities/Create Instancer Pivot', 'todo': 'Create Instancer Pivot'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
net = mapi.Network()
net.createNetwork(name="MASH1", geometry="Instancer")
cmds.select("MASH1_Instancer")
mel.eval("CreateInstancerPivot")
