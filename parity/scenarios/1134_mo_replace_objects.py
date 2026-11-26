"""Modify > Replace Objects (ReplaceObjects, defaults): a cube replaced by a sphere (sphere picked first, target last)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Replace Objects']}

import maya.cmds as cmds
import maya.mel as mel

src = cmds.polySphere(n="ball")[0]
tgt = cmds.polyCube(n="box")[0]
cmds.move(4, 1, 0, tgt)
cmds.rotate(0, 45, 0, tgt)
cmds.select(src, tgt)
mel.eval("ReplaceObjects")
out_all = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
