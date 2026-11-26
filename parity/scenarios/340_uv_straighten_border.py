"""UV Straighten Border: polyStraightenUVBorder -c 0 -pl 1 -bo 0 on a jittered plane's UV border."""
PARITY = {'tol': {'uv': 0.001}}

import maya.cmds as cmds

pl = cmds.polyPlane(sx=4, sy=4)[0]
for i, (du, dv) in enumerate([(0.03, 0.0), (0.0, -0.02), (-0.02, 0.01), (0.01, 0.03)]):
    cmds.polyEditUV(pl + ".map[%d]" % (i + 1), u=du, v=dv)
cmds.polyStraightenUVBorder(pl + ".map[*]", curvature=0, preserveLength=1, blendOriginal=0)
