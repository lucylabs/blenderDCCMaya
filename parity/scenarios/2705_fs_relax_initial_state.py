"""Fields/Solvers > Initial State > Relax Initial State (RelaxInitialState, default options) of a cloth."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Initial State/Relax Initial State'], 'limit': "Relax Initial State runs Maya's Nucleus solver over the cloth (default options): every point of the 2 x 2 plane drops 2.3097 cm (y 2 -> -0.3097) under nucleus gravity with its substeps and damping; the kit has no Nucleus solver (Blender's cloth integrator gives other numbers), so the command isn't faked"}

import maya.cmds as cmds
import maya.mel as mel

pl = cmds.polyPlane(n="cloth", w=2, h=2, sx=4, sy=4)[0]
cmds.move(0, 2, 0, pl)
cmds.select(pl)
mel.eval("nClothCreate")
cs = cmds.ls(type="nCloth")[0]
cmds.select(pl)
mel.eval("RelaxInitialState")
out_pts = [[round(v, 4) for v in cmds.pointPosition(pl + ".vtx[%d]" % i, world=True)] for i in (0, 12, 24)]
