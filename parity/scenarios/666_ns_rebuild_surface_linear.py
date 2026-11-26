"""rebuildSurface -du 1 -dv 1 -su 6 -sv 3 of a NURBS plane bent by moving two CVs (move on surface CVs)."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.nurbsPlane(ax=(0, 1, 0), w=6, u=3, v=3, n='pl')[0]
cmds.move(0, 2, 0, p + '.cv[1][1]', p + '.cv[2][2]', r=True)
cmds.rebuildSurface(p, rpo=True, rt=0, kr=0, su=6, du=1, sv=3, dv=1)
out_spans = cmds.getAttr(p + '.spansUV')[0]
