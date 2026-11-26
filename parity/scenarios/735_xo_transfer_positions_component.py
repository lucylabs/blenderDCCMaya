"""Mesh > Transfer Attributes, positions by component (transferAttributes -pos 1 -spa 3) between same-topology planes."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

src = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='src')[0]
cmds.move(0, 1, 0, src + '.vtx[12]', r=True)
cmds.move(0, -0.5, 0, src + '.vtx[6]', r=True)
dst = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n='dst')[0]
cmds.move(0, 0, 6, dst)
out_node = cmds.transferAttributes(src, dst, pos=1, nml=0, uvs=0, col=0, spa=3, sm=3)
out_p = cmds.pointPosition(dst + '.vtx[12]')
