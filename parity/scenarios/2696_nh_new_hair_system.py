"""nHair > Assign Hair System > New Hair System (assignHairSystem "") of selected follicles."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['nHair/Assign Hair System/New Hair System']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="scalp", w=2, h=2, sx=2, sy=2)[0]
cmds.select(pl)
mel.eval("CreateHair")
hs = cmds.ls(type="hairSystem")[0]
fol = cmds.ls(type="follicle")
folt = [cmds.listRelatives(f, parent=True)[0] for f in fol]
cmds.select(folt[:2])
mel.eval('assignHairSystem ""')
out_hs = sorted(cmds.ls(type="hairSystem"))
out_c = sorted(set(str((cmds.listConnections(f, type="hairSystem") or [None])[0]) for f in fol))
