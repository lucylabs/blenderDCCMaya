"""File > Open Scene (file -open -force) of a saved scene after File > New: its objects are back."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/Open Scene...']}

import maya.cmds as cmds

import os
D = "/tmp/claude-1000/parity13"
os.makedirs(D, exist_ok=True)
b = cmds.polyCube(n="box")[0]
cmds.move(1, 2, 3, b)
cmds.file(rename=os.path.join(D, "fi_open.ma"))
p = cmds.file(save=True, type="mayaAscii", force=True)
cmds.file(new=True, force=True)
cmds.file(p, open=True, force=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_tr = cmds.getAttr("box.translate")
out_name = os.path.splitext(cmds.file(q=True, shortName=True, sceneName=True))[0]
