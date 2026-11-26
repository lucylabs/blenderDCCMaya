"""nHair > Add Output Curves to Hair (AddCurvesToHairSystem) of a selected hair system."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Add Output Curves to Hair']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
hs = cmds.ls(type="hairSystem")[0]
cmds.select(hs)
mel.eval("AddCurvesToHairSystem")
out_nc = len(cmds.ls(type="nurbsCurve"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
