"""circle -nr 0 1 0 -r 2 -s 12 -c 1 0 0: a ground circle, 12 sections, centre offset."""
PARITY = {"issues": [11, 114], "tol": {}, "dump": ["nurbs"]}

import maya.cmds as cmds

out_nodes = cmds.circle(nr=(0, 1, 0), r=2, s=12, c=(1, 0, 0))
