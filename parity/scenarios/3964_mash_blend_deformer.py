"""MASH: MASH > Utilities > Create MASH Blend Deformer on two meshes."""
PARITY = {'dump': ['mash'], 'menu': 'MASH/Utilities/Create MASH Blend Deformer', 'todo': 'MASH Blend Deformer'}

import maya.cmds as cmds
import maya.mel as mel

cmds.loadPlugin("MASH", quiet=True)
import MASH.api as mapi  # noqa: E402

a = cmds.polyPlane(name="ground", w=10, h=10, sx=5, sy=5)[0]
b = cmds.polyPlane(name="target", w=10, h=10, sx=5, sy=5)[0]
cmds.move(0, 3, 0, b + ".vtx[0:35]", r=True)
cmds.select(b, a)
mel.eval("AddMashBlendDeformer")
out_nodes = sorted(cmds.ls(type=("MASH_BlendDeformer", "MASH_Waiter")))
