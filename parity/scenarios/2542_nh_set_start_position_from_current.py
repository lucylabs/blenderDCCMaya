"""nHair > Set Start Position > From Current (SetHairStartPositionFromCurrent) of a selected hair system: the follicle's curves."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Set Start Position/From Current']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
hs = cmds.ls(type="hairSystem")[0]
fol = sorted(cmds.listRelatives(cmds.ls(type="follicle"), parent=True))
cmds.select(fol)
mel.eval("SetHairStartPositionFromCurrent")
f = cmds.listRelatives(fol[0], shapes=True)[0]
out_c = sorted(cmds.listRelatives(fol[0], children=True, type="transform") or [])
out_sp = cmds.listConnections(f + ".startPosition", source=True, destination=False)
out_rp = cmds.listConnections(f + ".restPosition", source=True, destination=False)
out_rest = cmds.getAttr(f + ".restPose")
