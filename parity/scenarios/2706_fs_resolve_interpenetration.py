"""Fields/Solvers > Initial State > Resolve Interpenetration (ResolveInterpenetration, default options) of a cloth."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Initial State/Resolve Interpenetration']}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl)
mel.eval("ResolveInterpenetration")
out_pts = [[round(v, 4) for v in cmds.pointPosition(pl + ".vtx[%d]" % i, world=True)] for i in (0, 12, 24)]
