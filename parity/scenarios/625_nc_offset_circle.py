"""Curves > Offset > Offset Curve (offsetCurve -d 1) of a radius-3 circle (Y normal): Maya offsets it inward, a closed cubic of 15 spans."""
PARITY = {'limit': "offsetCurve = Maya's adaptive tolerance refit of the offset: the same radius-3 circle gives 15 uneven spans inward (d 1), 12 outward (d -1), 24 at tolerance 0.001, CVs off the symmetric places by up to 1e-3 (probes/p08); the refit's sample / knot rule is not recoverable from its outputs", "issues": [114], "tol": {"out": 1e-2}, "dump": ["nurbs"]}

import maya.cmds as cmds

c = cmds.circle(nr=(0, 1, 0), r=3, n='ring')[0]
out_nodes = cmds.offsetCurve(c, d=1, ch=True)
out_len = cmds.arclen(out_nodes[0])
