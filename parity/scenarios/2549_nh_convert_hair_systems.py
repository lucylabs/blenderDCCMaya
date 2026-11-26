"""nHair > Convert Selection > To Hair Systems (ConvertHairSelectionToHairSystems) of the selected hair system."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Convert Selection/To Hair Systems']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
hs = cmds.ls(type="hairSystem")[0]
fol = sorted(cmds.listRelatives(cmds.ls(type="follicle"), parent=True))
cmds.select(cmds.listRelatives(hs, parent=True))
mel.eval("ConvertHairSelectionToHairSystems")
sel = cmds.ls(sl=True)
out_n = len(sel)
out_types = sorted(set(cmds.nodeType(cmds.listRelatives(n, shapes=True)[0] if cmds.listRelatives(n, shapes=True) else n) for n in sel))
