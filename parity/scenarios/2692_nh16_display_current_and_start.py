"""nHair > Display > Current and Start (DisplayHairCurvesCurrentAndStart) of a hair system."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Display/Current and Start']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
hs = cmds.ls(type="hairSystem")[0]
fol = cmds.ls(type="follicle")
folt = [cmds.listRelatives(f, parent=True)[0] for f in fol]
cmds.select(hs)
mel.eval("DisplayHairCurvesCurrentAndStart")
out_v = sorted((c, cmds.getAttr(c + ".visibility")) for c in cmds.ls(type="nurbsCurve"))
