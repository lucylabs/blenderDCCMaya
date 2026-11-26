"""MASH: MASH > Utilities > Create Jiggle Deformer on a mesh."""
PARITY = {'dump': ['mash'], 'menu': 'MASH/Utilities/Create Jiggle Deformer', 'todo': 'MASH Jiggle deformer'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

target = cmds.polyPlane(name="ground", w=10, h=10, sx=5, sy=5)[0]
cmds.select(target)
mel.eval("AddMashJiggleDeformer")
out_nodes = sorted(cmds.ls(type=("MASH_Jiggle", "MASH_Waiter")))
