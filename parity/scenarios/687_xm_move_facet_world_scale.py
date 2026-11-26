"""polyMoveFacet -s 2 1 2 -pvt 0 0.5 0 (world scale about the face centre) on the top face."""
PARITY = {"issues": [321], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyMoveFacet(m + '.f[1]', s=(2, 1, 2), pvt=(0, 0.5, 0))
