"""polyMoveFacet -ls 0.5 0.5 1 (local scale) plus -ltz 0.5 on the top face of a cube."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyMoveFacet(m + '.f[1]', ls=(0.5, 0.5, 1), ltz=0.5)
