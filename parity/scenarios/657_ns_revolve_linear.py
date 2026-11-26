"""revolve -d 1 -s 6 (linear sweep: a faceted surface)."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

prof = cmds.curve(d=3, p=[(1, 0, 0), (3, 1, 0), (2, 3, 0), (3, 5, 0), (1, 6, 0)], n='profile')
out_nodes = cmds.revolve(prof, d=1, s=6, ax=(0, 1, 0))
out_deg = cmds.getAttr(out_nodes[0] + '.degreeUV')[0]
