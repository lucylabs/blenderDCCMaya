"""polyTransfer -v 1 -ao src (vertex positions from an alternate object of the same topology)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

src = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='src')[0]
cmds.move(0, 1, 0, src + '.vtx[12]', r=True)
cmds.move(0, -0.5, 0, src + '.vtx[6]', r=True)
dst = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='dst')[0]
cmds.move(0, 0, 6, dst)
out_node = cmds.polyTransfer(dst, ao=src, v=True, uv=False, vc=False)
out_p = cmds.pointPosition(dst + '.vtx[12]')
