"""Generate > Remove Brush Sharing (RemoveBrushSharing) of two strokes made with one brush."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Remove Brush Sharing']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
cmds.select(c)
mel.eval("AttachBrushToCurves")
st = sorted(cmds.ls(type="stroke"))
stt = cmds.listRelatives(st[0], parent=True)[0]
c2 = cmds.curve(n="path2", d=3, p=[(0, 0, 2), (1, 1, 2), (2, 0, 2), (3, 1, 2)])
cmds.select(c2)
mel.eval("AttachBrushToCurves")
st = sorted(cmds.ls(type="stroke"))
stts = [cmds.listRelatives(x, parent=True)[0] for x in st]
cmds.select(stts)
mel.eval("RemoveBrushSharing")
out_b = sorted(set(cmds.listConnections(x + ".brush")[0] for x in st))
out_st = sorted(cmds.ls(type="stroke"))
out_br = sorted(cmds.ls(type="brush"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
