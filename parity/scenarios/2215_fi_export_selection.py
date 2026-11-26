"""File > Export Selection (file -exportSelected mayaAscii) of the sphere, imported into a new scene."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/Export Selection...']}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")
os.makedirs(D, exist_ok=True)
b = cmds.polyCube(n="box")[0]
s = cmds.polySphere(n="ball")[0]
cmds.move(0, 3, 0, s)
cmds.select(s)
p = cmds.file(os.path.join(D, "x_sel.ma"), exportSelected=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(p, i=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_ty = cmds.getAttr("ball.translateY")
