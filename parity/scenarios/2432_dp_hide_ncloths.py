"""Display > Hide > nCloths (HideNCloths): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Hide/nCloths']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
mel.eval("HideNCloths")
out_v = sorted((t, cmds.getAttr(t + ".visibility")) for t in cmds.ls(transforms=True) if t not in ("persp", "top", "front", "side"))
