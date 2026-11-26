"""Mesh > Cleanup basics (polyClean): a 3x3 plane's middle edges deleted without their vertices, then polyClean
removes the winged vertices / stray edges."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=3, h=3, sx=3, sy=3, n="pl")[0]
cmds.polyDelEdge(p + ".e[4]", p + ".e[5]", cleanVertices=False, ch=1)
out_before = cmds.polyEvaluate(p, vertex=True, edge=True, face=True)
cmds.polyClean(p, cleanEdges=True, cleanVertices=True, cleanPartialUVMapping=True)
out_after = cmds.polyEvaluate(p, vertex=True, edge=True, face=True)
