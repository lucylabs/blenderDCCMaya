"""Legacy Unfold: unfold -ps 1 (pin selected) with the plane's border UVs pinned."""
PARITY = {'tol': {'uv': 0.01}}

import maya.cmds as cmds

pl = cmds.polyPlane(w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 0.6, 0, pl + ".vtx[12]", relative=True)
cmds.polyPlanarProjection(pl + ".f[*]", mapDirection="y")
border = [pl + ".map[%d]" % i for i in (0, 1, 2, 3, 4, 5, 9, 10, 14, 15, 19, 20, 21, 22, 23, 24)]
cmds.unfold(border + [pl + ".map[6:8]", pl + ".map[11:13]", pl + ".map[16:18]"], iterations=1000,
            stoppingThreshold=0.001, pinSelected=False, pinUvBorder=True, globalBlend=0, globalMethodBlend=0.5,
            optimizeAxis=0, useScale=False)
