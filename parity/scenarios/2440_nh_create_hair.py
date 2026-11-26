"""nHair > Create Hair (CreateHair, default options) on a 2x2 plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Create Hair']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
out_hs = cmds.ls(type="hairSystem")
out_f = len(cmds.ls(type="follicle"))
out_nu = cmds.ls(type="nucleus")
