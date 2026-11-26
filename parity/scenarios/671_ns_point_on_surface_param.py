"""pointOnSurface -top 1 (turnOnPercentage) at 0.5 0.5 on a NURBS cylinder (radius 2, 8 sections, 2 spans)."""
PARITY = {"issues": [114, 138], "tol": {"out": 1e-3}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.cylinder(ax=(0, 1, 0), r=2, hr=2, s=8, nsp=2, n='cyl')[0]
out_p = cmds.pointOnSurface(p, top=True, u=0.5, v=0.5, p=True)
out_n = cmds.pointOnSurface(p, top=True, u=0.5, v=0.5, nn=True)
