"""Graph Editor > Edit > Change Curve Color (animCurve useCurveColor / curveColor) of a keyed channel."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Change Curve Color']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
for t, v in ((1, 0), (10, 5)):
    cmds.setKeyframe(b, at="tx", t=t, v=v)
    cmds.setKeyframe(b, at="ry", t=t, v=v * 9)
cv = sorted(cmds.keyframe(b, q=True, name=True))
cmds.setAttr(cv[0] + ".useCurveColor", 1)
cmds.setAttr(cv[0] + ".curveColor", 1, 0.5, 0, type="double3")
out_use = [cmds.getAttr(c + ".useCurveColor") for c in cv]
out_col = cmds.getAttr(cv[0] + ".curveColor")
