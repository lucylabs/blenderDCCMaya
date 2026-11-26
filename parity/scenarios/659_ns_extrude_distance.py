"""extrude -et 0 (distance) -l 5 along Z of a CV curve."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

c = cmds.curve(d=3, p=[(0, 0, 0), (2, 3, 0), (4, -1, 0), (6, 2, 0)], n='crv')
out_nodes = cmds.extrude(c, et=0, d=(0, 0, 1), l=5)
out_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]
