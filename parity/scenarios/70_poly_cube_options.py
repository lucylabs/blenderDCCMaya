"""polyCube -w 2 -h 3 -d 4 -sx 2 -sy 3 -sz 4: counts, positions, UVs."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

out_node = cmds.polyCube(w=2, h=3, d=4, sx=2, sy=3, sz=4)
