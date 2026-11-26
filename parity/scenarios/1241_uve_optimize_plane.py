"""UV Editor > Modify > Optimize (u3dOptimize, defaults) on a distorted plane."""
PARITY = {'limit': 'Maya Unfold3D algorithm', 'tol': {'uv': 0.001}, 'skip': [], 'menu': ['UV Editor/Modify/Optimize']}

import maya.cmds as cmds

p = cmds.polyPlane(n="sheet", sx=4, sy=4)[0]
cmds.polyEditUV(p + ".map[6]", u=0.1, v=0.1)
cmds.polyEditUV(p + ".map[12]", u=-0.08, v=0.05)
cmds.u3dOptimize(p)
