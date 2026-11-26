"""nHair > Randomize Follicles (RandomizeFollicles, default options) of the selected follicles."""
PARITY = {'limit': "Maya's random number generator: the follicles' new U / V (golden fol[0] 0.1875 0.0625 -> 0.1957 0.0874) can't be reproduced; follicle names, count, curves and selection match", 'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Randomize Follicles']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
hs = cmds.ls(type="hairSystem")[0]
fol = sorted(cmds.listRelatives(cmds.ls(type="follicle"), parent=True))
cmds.select(fol)
mel.eval("RandomizeFollicles")
f = cmds.listRelatives(fol[0], shapes=True)[0]
out_uv = [round(cmds.getAttr(f + ".parameterU"), 4), round(cmds.getAttr(f + ".parameterV"), 4)]
