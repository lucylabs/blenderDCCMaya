"""Effects > Smoke (Smoke, default options) of a selected sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Effects/Smoke']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball")[0]
cmds.select(s)
mel.eval("Smoke")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
