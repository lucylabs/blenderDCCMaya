"""Generate > Curve Utilities > Transfer All Strokes to new Object (PfxBrushTransfer): a painted plane's stroke, then a sphere."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Curve Utilities/Transfer All Strokes to new Object']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
cmds.select(c)
mel.eval("AttachBrushToCurves")
st = sorted(cmds.ls(type="stroke"))
stt = cmds.listRelatives(st[0], parent=True)[0]
s = cmds.polySphere(n="ball")[0]
cmds.select(stt, s)
mel.eval("PfxBrushTransfer")
out_st = sorted(cmds.ls(type="stroke"))
out_br = sorted(cmds.ls(type="brush"))
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
