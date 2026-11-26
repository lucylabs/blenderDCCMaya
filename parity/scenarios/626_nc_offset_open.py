"""offsetCurve -d 0.5 of an open planar CV curve in the XY plane (normal Z)."""
PARITY = {'limit': "offsetCurve = Maya's adaptive tolerance refit of the offset (probes/p08: the open C curve gives 8 / 3 / 11 uneven spans for tolerance 0.01 / 0.1 / 0.001, CVs not on any uniform or chord fit); the refit's sample / knot rule is not recoverable from its outputs", "issues": [114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

crv = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)], n="crv")
out_nodes = cmds.offsetCurve(crv, d=0.5, nr=(0, 0, 1))
out_spans = cmds.getAttr(out_nodes[0] + '.spans')
