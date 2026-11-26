"""Generate > Apply Settings to Last Stroke (ApplySettingsToLastStroke)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Apply Settings to Last Stroke']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
cmds.select(c)
mel.eval("AttachBrushToCurves")
st = sorted(cmds.ls(type="stroke"))
stt = cmds.listRelatives(st[0], parent=True)[0]
mel.eval("ApplySettingsToLastStroke")
b = cmds.listConnections(st[0] + ".brush")[0]
out_bw = cmds.getAttr(b + ".brushWidth")
out_st = sorted(cmds.ls(type="stroke"))
out_br = sorted(cmds.ls(type="brush"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
