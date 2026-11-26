"""File > Export All (file -exportAll mayaAscii), then File > Import (file -import) into a new scene with a cone."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/Export All...', 'File/Import...']}

import maya.cmds as cmds

import os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "files", "b14")
os.makedirs(D, exist_ok=True)
b = cmds.polyCube(n="box")[0]
cmds.move(1, 2, 3, b)
cmds.polySphere(n="ball")
p = cmds.file(os.path.join(D, "x_all.ma"), exportAll=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.polyCone(n="cone")
cmds.file(p, i=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_tr = cmds.getAttr("box.translate")
