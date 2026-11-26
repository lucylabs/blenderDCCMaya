"""polySphere -r 2 -sx 8 -sy 6."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

out_node = cmds.polySphere(r=2, sx=8, sy=6)
