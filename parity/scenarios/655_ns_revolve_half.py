"""revolve -ssw 0 -esw 180 -s 4 (half revolution, 4 segments)."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

prof = cmds.curve(d=3, p=[(1, 0, 0), (3, 1, 0), (2, 3, 0), (3, 5, 0), (1, 6, 0)], n='profile')
out_nodes = cmds.revolve(prof, ssw=0, esw=180, s=4, ax=(0, 1, 0))
out_spans = cmds.getAttr(out_nodes[0] + '.spansUV')[0]
