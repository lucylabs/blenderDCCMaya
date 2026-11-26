"""Fluids > Make Motion Field (MakeMotionField): a sphere, then the container."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fluids/Make Motion Field']}

import maya.cmds as cmds
import maya.mel as mel

mel.eval("Create3DContainer")
fs = cmds.ls(type="fluidShape")[0]
ft = cmds.listRelatives(fs, parent=True)[0]
s = cmds.polySphere(n="ball")[0]
cmds.select(s, ft)
mel.eval("MakeMotionField")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_f = sorted(set(cmds.nodeType(n) for n in cmds.ls(type="field")))
