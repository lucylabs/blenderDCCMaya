"""transferAttributes -uvs 2 -spa 0 (UVs, world) from a planar-projected plane to an identical plane."""
PARITY = {"issues": [], "tol": {}, "skip": []}

import maya.cmds as cmds

src = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n='src')[0]
cmds.polyEditUV(src + '.map[*]', u=0.25, v=0.1)
dst = cmds.polyPlane(w=4, h=4, sx=2, sy=2, n='dst')[0]
cmds.transferAttributes(src, dst, uvs=2, pos=0, spa=0, sus='map1', tus='map1')
out_uv = cmds.polyEditUV(dst + '.map[0]', q=True)
