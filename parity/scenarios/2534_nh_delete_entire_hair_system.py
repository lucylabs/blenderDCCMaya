"""nHair > Delete Entire Hair System (DeleteEntireHairSystem) of a selected hair system."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Delete Entire Hair System']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
hs = cmds.ls(type="hairSystem")[0]
fol = sorted(cmds.listRelatives(cmds.ls(type="follicle"), parent=True))
cmds.select(cmds.listRelatives(hs, parent=True))
mel.eval("DeleteEntireHairSystem")
out_hs = cmds.ls(type="hairSystem")
out_f = len(cmds.ls(type="follicle"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
