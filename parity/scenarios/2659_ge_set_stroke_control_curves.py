"""Generate > Curve Utilities > Set Stroke Control Curves (SetStrokeControlCurves): a stroke, then two curves."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Curve Utilities/Set Stroke Control Curves']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
cmds.select(c)
mel.eval("AttachBrushToCurves")
st = sorted(cmds.ls(type="stroke"))
stt = cmds.listRelatives(st[0], parent=True)[0]
k1 = cmds.curve(n="ctlA", d=1, p=[(0, 2, 0), (3, 2, 0)])
k2 = cmds.curve(n="ctlB", d=1, p=[(0, 3, 0), (3, 3, 0)])
cmds.select(stt, k1, k2)
mel.eval("SetStrokeControlCurves")
out_cc = sorted(cmds.listConnections(st[0], source=True, destination=False, type="nurbsCurve", shapes=True) or [])
