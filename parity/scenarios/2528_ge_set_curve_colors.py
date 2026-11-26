"""Graph Editor > Edit > Set Curve Colors (the curve's useCurveColor on, curveColor)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Graph Editor/Edit/Set Curve Colors...']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.setKeyframe(b, at="tx", t=1, v=0)
cmds.setKeyframe(b, at="tx", t=10, v=5)
cv = cmds.listConnections(b + ".tx")[0]
cmds.setAttr(cv + ".useCurveColor", 1)
cmds.setAttr(cv + ".curveColor", 1, 0.5, 0, type="double3")
out_u = cmds.getAttr(cv + ".useCurveColor")
out_c = cmds.getAttr(cv + ".curveColor")
