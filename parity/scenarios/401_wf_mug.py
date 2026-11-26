"""Workflow: model a mug. Cylinder, inset and push the top cap down for the inside, extrude two side faces twice for a
block handle, bevel the rim edges, soften edges."""
PARITY = {"limit": "polyBevel3 -segments 2 on e[48:59] (ids taken before the extrudes): 6 of the 32 new points, at the bevel chain's ends beside the extruded handle (around (0.87, -1..-0.5, -0.5)), differ by up to 0.008; probes/p61: every step before the bevel matches Maya exactly (cylinder, inset, extrudes), so it is Maya's end placement for a 2-segment chain there, not identified", "tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

mug = cmds.polyCylinder(r=1, h=2, sx=12, sy=4, n="mug")[0]
# sides f[0:47] row by row, caps f[48] (bottom), f[49] (top)
rim = cmds.ls(cmds.polyListComponentConversion(mug + ".f[49]", fromFace=True, toEdge=True), flatten=True)
cmds.polyExtrudeFacet(mug + ".f[49]", offset=0.1, ch=1)
cmds.polyExtrudeFacet(mug + ".f[49]", localTranslateZ=-1.7, ch=1)
cmds.polyExtrudeFacet(mug + ".f[12]", mug + ".f[24]", keepFacesTogether=True, localTranslateZ=0.6, ch=1)
cmds.polyExtrudeFacet(mug + ".f[12]", mug + ".f[24]", keepFacesTogether=True, localTranslateZ=0.3, ch=1)
cmds.polyBevel3(rim, fraction=0.3, offsetAsFraction=True, segments=2, ch=1)
cmds.polySoftEdge(mug, angle=40, ch=1)
out_rim = rim
out_counts = cmds.polyEvaluate(mug, vertex=True, face=True)
out_bbox = cmds.exactWorldBoundingBox(mug)
