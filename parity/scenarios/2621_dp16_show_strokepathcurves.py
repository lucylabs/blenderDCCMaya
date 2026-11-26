"""Display > Show > Stroke Path Curves (ShowStrokePathCurves): the visibility of those objects."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Display/Show/Show Geometry/Stroke Path Curves']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.curve(n="path", d=3, p=[(0, 0, 0), (1, 1, 0), (2, 0, 0), (3, 1, 0)])
cmds.select(c)
mel.eval("AttachBrushToCurves")
st = sorted(cmds.ls(type="stroke"))
stt = cmds.listRelatives(st[0], parent=True)[0]
mel.eval("HideStrokePathCurves")
mel.eval("ShowStrokePathCurves")
out_v = sorted((t, cmds.getAttr(t + ".visibility")) for t in cmds.ls(transforms=True) if t not in ("persp", "top", "front", "side"))
