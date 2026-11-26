"""Effects > Shatter (Shatter, default options)."""
PARITY = {'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Effects/Shatter']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]
cmds.select(b)
mel.eval("Shatter")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_types = sorted(set(cmds.nodeType(n) for n in cmds.ls(dag=True, shapes=True)) - {"camera"})
