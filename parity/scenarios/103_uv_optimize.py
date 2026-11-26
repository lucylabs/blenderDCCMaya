"""UV > Optimize (u3dOptimize, menu defaults) on a 2x2 plane whose center UV was pulled off."""
PARITY = {'limit': 'Maya Unfold3D algorithm', "issues": [498, 510, 521], "tol": {"uv": 1e-3}}

import maya.cmds as cmds

plane = cmds.polyPlane(sx=2, sy=2)[0]
cmds.polyEditUV(plane + ".map[4]", u=0.2, v=0.1, relative=True)
cmds.u3dOptimize(plane, ite=1, pow=1, sa=1, bi=0, tf=1, ms=1024, rs=0)
