"""polyLayoutUV with default flags on a cube (legacy Layout)."""
PARITY = {"issues": [486], "tol": {}}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_node = cmds.polyLayoutUV(cube, ch=1)
