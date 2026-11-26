"""polyExtrudeFacet -kft 0 -divisions 2 -ltz 1 on two adjacent cube faces (top and right)."""
PARITY = {"issues": [184, 418], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
out_node = cmds.polyExtrudeFacet(m + '.f[1]', m + '.f[4]', kft=False, divisions=2, ltz=1)
out_counts = cmds.polyEvaluate(m, v=True, f=True)
