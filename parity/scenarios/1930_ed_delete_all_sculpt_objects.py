"""Edit > Delete All by Type > Sculpt Objects (DeleteAllSculptObjects) after a sculpt deformer on a sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete All by Type/Sculpt Objects']}

import maya.cmds as cmds
import maya.mel as mel

b = cmds.polySphere(n="ball")[0]
sc = cmds.sculpt(b)
cmds.select(clear=True)
mel.eval("DeleteAllSculptObjects")
out_s = cmds.ls(type="sculpt")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
