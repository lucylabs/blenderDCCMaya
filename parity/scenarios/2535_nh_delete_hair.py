"""nHair > Delete Hair (DeleteHair) of two selected follicles."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Delete Hair']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
hs = cmds.ls(type="hairSystem")[0]
fol = sorted(cmds.listRelatives(cmds.ls(type="follicle"), parent=True))
cmds.select(fol[:2])
mel.eval("DeleteHair")
out_f = len(cmds.ls(type="follicle"))
out_hs = cmds.ls(type="hairSystem")
