"""Fields/Solvers > Initial State > Set From Mesh (SetNClothStartFromMesh): a moved copy, then the cloth."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Initial State/Set From Mesh']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
r = cmds.polyPlane(n="shapeMesh", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 3, 0, r)
cmds.select(r, pl)
mel.eval("SetNClothStartFromMesh")
out_pts = [[round(v, 4) for v in cmds.pointPosition(pl + ".vtx[%d]" % i, world=True)] for i in (0, 12, 24)]
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
