"""Workflow: combine / separate round trip. Cube, sphere and cylinder moved apart, combined, history deleted,
separated, parts renamed and ungrouped to world."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube()[0]
b = cmds.polySphere(r=0.5, sx=8, sy=6)[0]
c = cmds.polyCylinder(r=0.5, h=1, sx=8)[0]
cmds.move(2, 0, 0, b)
cmds.move(-2, 0, 0, c)
merged = cmds.polyUnite(a, b, c, ch=1, n="combined")[0]
cmds.delete(merged, constructionHistory=True)
parts = cmds.polySeparate(merged, ch=0)
out_parts = parts
renamed = [cmds.rename(p, "piece_%d" % i) for i, p in enumerate(parts)]
cmds.ungroup(merged)
out_renamed = renamed
out_counts = [cmds.polyEvaluate(p, vertex=True) for p in renamed]
