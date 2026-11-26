"""Edit > Delete All by Type > Sounds (DeleteAllSounds) with two audio nodes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Sounds']}

import maya.cmds as cmds
import maya.mel as mel

cmds.createNode("audio", n="snd1")
cmds.createNode("audio", n="snd2")
cmds.polyCube(n="box")
mel.eval("DeleteAllSounds")
out_a = cmds.ls(type="audio")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
