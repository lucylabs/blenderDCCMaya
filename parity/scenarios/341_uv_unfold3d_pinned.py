"""UV Unfold with pins: polyPinUV on two corner UVs of a planar-mapped bent plane, then u3dUnfold."""
PARITY = {'limit': 'Maya Unfold3D algorithm', 'tol': {'uv': 0.01}}

import maya.cmds as cmds

pl = cmds.polyPlane(w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 0.6, 0, pl + ".vtx[10:14]", relative=True)
cmds.polyPlanarProjection(pl + ".f[*]", mapDirection="y")
cmds.polyPinUV(pl + ".map[0]", pl + ".map[4]", value=(1, 1))
cmds.u3dUnfold(pl, iterations=1, pack=False, borderintersection=True, triangleflip=True, mapsize=1024, roomspace=0)
