"""Generate > Set Modifier Fill Object (PfxSetLineModifierObject): a line modifier, then a sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Set Modifier Fill Object']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
cmds.select(c)
mel.eval("AttachBrushToCurves")
st = sorted(cmds.ls(type="stroke"))
stt = cmds.listRelatives(st[0], parent=True)[0]
cmds.select(stt)
mel.eval("CreateLineModifier")
lm = cmds.ls(type="lineModifier")[0]
s = cmds.polySphere(n="ball")[0]
cmds.select(cmds.listRelatives(lm, parent=True)[0], s)
mel.eval("PfxSetLineModifierObject")
out_c = cmds.listConnections(lm, source=True, destination=False, shapes=True)
