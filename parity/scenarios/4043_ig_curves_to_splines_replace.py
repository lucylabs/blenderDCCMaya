"""Curve to Spline on a description that already has splines: the curves replace them; alignToNormal off."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Generate/Interactive Groom Editor'], 'dump': ['xgen'], 'todo': 'root snapping of Curve to Spline'}

import maya.cmds as cmds

plane = cmds.polyPlane(w=10, h=10, sx=2, sy=2)[0]
c1 = cmds.curve(p=[(0, 0, 0), (0, 1, 0.5), (0.5, 2, 1), (1, 3, 1), (1.5, 3.5, 1), (2, 4, 1)], d=3)
c2 = cmds.curve(p=[(3, 0, 3), (3, 1, 3), (3, 2, 3), (3, 3, 3)], d=3)
desc = cmds.xgmCreateSplineDescription(plane, name="groom", density=0.04, length=2.0, cvCount=5, generatorSeed=1, createDefaultHair=True)
c2s = cmds.createNode("xgmCurveToSpline")
cmds.connectAttr(cmds.listRelatives(c1, shapes=True)[0] + ".worldSpace[0]", c2s + ".inputCurves[0]")
cmds.connectAttr(cmds.listRelatives(c2, shapes=True)[0] + ".worldSpace[0]", c2s + ".inputCurves[1]")
cmds.connectAttr("groom_base.outMeshData", c2s + ".inMeshData")
cmds.connectAttr("sculpt.outSplineData", c2s + ".inSplineData")
cmds.connectAttr(c2s + ".outSplineData", "groom_Shape.inSplineData", force=True)
cmds.setAttr(c2s + ".alignToNormal", False)
out_desc = desc
out_count = cmds.xgmSplineQuery("groom_Shape", splineCount=True)
