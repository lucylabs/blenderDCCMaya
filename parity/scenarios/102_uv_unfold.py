"""UV > Unfold (u3dUnfold, menu defaults) on a 2x2 plane whose center UV was pulled off (polyEditUV)."""
PARITY = {'limit': 'Maya Unfold3D algorithm', "issues": [485, 504], "tol": {"uv": 1e-3}}

import maya.cmds as cmds

plane = cmds.polyPlane(sx=2, sy=2)[0]
cmds.polyEditUV(plane + ".map[4]", u=0.2, v=0.1, relative=True)
cmds.u3dUnfold(plane, ite=1, p=0, bi=1, tf=1, ms=1024, rs=0)
