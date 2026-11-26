"""Default polyPlatonic (Platonic Solids, modelingToolkit)."""
PARITY = {"issues": [], "tol": {}}

import maya.cmds as cmds

out_node = cmds.polyPlatonic()
