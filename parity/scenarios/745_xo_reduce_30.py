"""Mesh > Reduce (polyReduce -ver 1 -p 30) of a 20 x 20 sphere: counts and bounds."""
PARITY = {'limit': 'polyReduce face count = Maya quadric tie-break order: vertex counts match, but a rigid rotation of the same sphere changes Maya\'s own face count (probes/p51: 255 -> 265 / 250 / 260 / 262; 1e-4 jitter 272 / 277 / 251), so which equal-cost edges collapse first is decided by float rounding inside Maya', "issues": [], "tol": {"out": 0.5}, "skip": ["uvs", "points"]}

import maya.cmds as cmds

m = cmds.polySphere(sx=20, sy=20, n='ball')[0]
cmds.polyReduce(m, ver=1, p=30)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
