"""File > New Scene (file -new -force) after making two cubes: an empty scene."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['File/New Scene']}

import maya.cmds as cmds

cmds.polyCube(n="box")
cmds.polySphere(n="ball")
out_r = cmds.file(new=True, force=True)
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_mod = cmds.file(q=True, modified=True)
