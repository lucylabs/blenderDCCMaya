"""Workflow: model a pillar. Cylinder with 6 rows; the middle side rows scaled in (polyExtrudeFacet localScale),
both caps inset and pushed, top and bottom loops bevelled."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyCylinder(r=1, h=6, sx=16, sy=6, n="pillar")[0]
mid = "%s.f[16:79]" % p          # rows 1-4 of 16 faces
cmds.polyExtrudeFacet(mid, keepFacesTogether=True, offset=0.05, localTranslateZ=-0.1, ch=1)
caps = [p + ".f[96]", p + ".f[97]"]
cmds.polyExtrudeFacet(caps, keepFacesTogether=False, offset=0.2, ch=1)
cmds.polyExtrudeFacet(caps, keepFacesTogether=False, localTranslateZ=0.2, ch=1)
out_counts = cmds.polyEvaluate(p, vertex=True, face=True)
out_bbox = cmds.exactWorldBoundingBox(p)
