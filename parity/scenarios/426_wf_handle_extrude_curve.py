"""Workflow: mug handle by extrude along a curve. Cylinder, one side face extruded along an arc curve
(polyExtrudeFacet -inputCurve, 6 divisions, taper 0.6)."""
PARITY = {"tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCylinder(r=1, h=2, sx=12, sy=3, n="mug")[0]
crv = cmds.curve(p=[(1, 0.3, 0), (1.8, 0.4, 0), (2.0, -0.2, 0), (1.2, -0.6, 0)], degree=3, n="handle_crv")
out_node = cmds.polyExtrudeFacet(m + ".f[12]", inputCurve=crv, divisions=6, taper=0.6, ch=1)
out_counts = cmds.polyEvaluate(m, vertex=True, face=True)
out_bbox = cmds.exactWorldBoundingBox(m)
