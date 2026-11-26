"""nHair > Convert Selection > To Rest Curve End CVs (ConvertHairSelectionToRestCurveEndCVs) of two selected follicles."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Convert Selection/To Rest Curve End CVs']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
hs = cmds.ls(type="hairSystem")[0]
fol = cmds.ls(type="follicle")
folt = [cmds.listRelatives(f, parent=True)[0] for f in fol]
cmds.select(folt[:2])
mel.eval("ConvertHairSelectionToRestCurveEndCVs")
out_sel = cmds.ls(sl=True)
