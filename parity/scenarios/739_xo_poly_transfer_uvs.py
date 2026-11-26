"""polyTransfer -uv 1 -ao src (UVs only) from a plane whose UVs were moved."""
PARITY = {"issues": [], "tol": {}, "skip": []}

import maya.cmds as cmds

src = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='src')[0]
cmds.polyEditUV(src + '.map[*]', u=0.5, v=0.0)
dst = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n='dst')[0]
cmds.polyTransfer(dst, ao=src, uv=True, v=False)
out_uv = cmds.polyEditUV(dst + '.map[4]', q=True)
