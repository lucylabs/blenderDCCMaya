"""MASH: MASH > Create MASH Network (CreateMashNetwork) on a selected cube: Repro output, Linear distribution of 10 points."""
PARITY = {'dump': ['mash'], 'menu': 'MASH/Create MASH Network'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

cube = cmds.polyCube(name="box")[0]
cmds.select(cube)
mel.eval("CreateMashNetwork")
out_nodes = sorted(cmds.ls(type=("MASH_Waiter", "MASH_Distribute", "MASH_Repro")))
