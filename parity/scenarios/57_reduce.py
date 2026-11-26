"""Mesh > Reduce a 20x20 sphere to 50 percent (polyReduce defaults): counts and bounding box only."""
PARITY = {'limit': 'polyReduce face count = Maya quadric tie-break order: vertex counts match, but a rigid rotation of the same sphere changes Maya\'s own face count (probes/p51: 255 -> 265 / 250 / 260 / 262; 1e-4 jitter 272 / 277 / 251), so which equal-cost edges collapse first is decided by float rounding inside Maya', "issues": [], "tol": {}, "skip": ["uvs", "points"]}

import maya.cmds as cmds

ball = cmds.polySphere()[0]
out_node = cmds.polyReduce(ball, ver=1, percentage=50, ch=1)
out_counts = cmds.polyEvaluate(ball, vertex=True, face=True)
