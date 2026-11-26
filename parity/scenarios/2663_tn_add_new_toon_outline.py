"""Toon > Assign Outline > Add New Toon Outline (AssignNewPfxToon) of a selected sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Toon/Assign Outline/Add New Toon Outline']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polySphere(n="ball")[0]
cmds.select(b)
mel.eval("AssignNewPfxToon")
out_pt = sorted(cmds.ls(type="pfxToon"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
