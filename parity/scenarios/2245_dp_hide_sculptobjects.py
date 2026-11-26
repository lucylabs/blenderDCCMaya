"""Display > Hide > Hide Deformers/Sculpt Objects (HideSculptObjects): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Hide/Hide Deformers/Sculpt Objects']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.polySphere(n="ball")[0]
sc = cmds.sculpt(s, n="sc1")
tr = [sc[1], sc[2]]
mel.eval("HideSculptObjects")
out_v = [cmds.getAttr(t + ".visibility") for t in tr]
