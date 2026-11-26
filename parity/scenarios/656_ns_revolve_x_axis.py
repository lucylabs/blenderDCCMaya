"""revolve -ax 1 0 0 (about X) of a profile curve, 6 segments."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

prof = cmds.curve(d=3, p=[(1, 0, 0), (3, 1, 0), (2, 3, 0), (3, 5, 0), (1, 6, 0)], n='profile')
out_nodes = cmds.revolve(prof, ax=(1, 0, 0), s=6)
