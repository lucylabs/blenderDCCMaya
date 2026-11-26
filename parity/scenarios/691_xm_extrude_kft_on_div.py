"""polyExtrudeFacet -kft 1 -divisions 3 -ltz 1.5 on two adjacent cube faces."""
PARITY = {"issues": [184, 418], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyExtrudeFacet(m + '.f[1]', m + '.f[4]', kft=True, divisions=3, ltz=1.5)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
