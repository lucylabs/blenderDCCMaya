"""Interactive Groom Editor > Curve to Spline modifier (xgmCurveToSpline) fed by a cubic and a linear NURBS curve: the description's splines become the curves."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Interactive Groom Editor'], 'dump': ['xgen'], 'todo': "root snapping of Curve to Spline (Maya moves a root 0.0034 cm towards the plane's centre)"}

import maya.cmds as cmds

plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
c1 = cmds.curve(p=[(1, 0, 1), (1, 1, 1), (1.5, 2, 1), (2, 3, 1)], d=3)
c2 = cmds.curve(p=[(-2, 0, -2), (-2, 1, -2.5), (-2, 2, -3)], d=1)
desc = cmds.xgmCreateSplineDescription(plane, name="groom", cvCount=5)
c2s = cmds.createNode("xgmCurveToSpline")
cmds.connectAttr(cmds.listRelatives(c1, shapes=True)[0] + ".worldSpace[0]", c2s + ".inputCurves[0]")
cmds.connectAttr(cmds.listRelatives(c2, shapes=True)[0] + ".worldSpace[0]", c2s + ".inputCurves[1]")
cmds.connectAttr("groom_base.outMeshData", c2s + ".inMeshData")
cmds.connectAttr("sculpt.outSplineData", c2s + ".inSplineData")
cmds.connectAttr(c2s + ".outSplineData", "groom_Shape.inSplineData", force=True)
out_desc = desc
out_count = cmds.xgmSplineQuery("groom_Shape", splineCount=True)
