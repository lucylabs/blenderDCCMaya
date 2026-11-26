"""pointOnSurface -u 0.3 -v 0.6 on a NURBS sphere: position, normalized normal, tangents."""
PARITY = {"issues": [114, 138], "tol": {"out": 1e-3}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.sphere(r=2, n='ball')[0]
out_p = cmds.pointOnSurface(s, u=0.3, v=0.6, p=True)
out_nn = cmds.pointOnSurface(s, u=0.3, v=0.6, nn=True)
out_ntu = cmds.pointOnSurface(s, u=0.3, v=0.6, ntu=True)
out_ntv = cmds.pointOnSurface(s, u=0.3, v=0.6, ntv=True)
