"""Graph Editor > Edit > Remove Curve Color (animCurve useCurveColor 0) after Change Curve Color."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Remove Curve Color']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (10, 5)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
    cmds.setKeyframe(b, at="ry", t=t, v=v * 9)
cv = sorted(cmds.keyframe(b, q=True, name=True))
cmds.setAttr(cv[0] + ".useCurveColor", 1)
cmds.setAttr(cv[0] + ".useCurveColor", 0)
out_use = [cmds.getAttr(c + ".useCurveColor") for c in cv]
