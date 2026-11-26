"""transferAttributes -pos 1 -spa 0 (world, closest point) from a radius-1 sphere onto an overlapping radius-1.5 sphere."""
PARITY = {"issues": [], "tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

src = cmds.polySphere(r=1, sx=12, sy=8, n='src')[0]
dst = cmds.polySphere(r=1.5, sx=8, sy=6, n='dst')[0]
cmds.transferAttributes(src, dst, pos=1, spa=0, sm=0)
out_p = cmds.pointPosition(dst + '.vtx[0]')
