"""Surfaces > Move Seam (MoveSurfaceSeam) of a NURBS sphere to the isoparm u[1]."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Surfaces/Move Seam']}

import maya.cmds as cmds
import maya.mel as mel

s = cmds.sphere(n="ns")[0]
cmds.select(s + ".v[2]")
mel.eval("MoveSurfaceSeam")
out_cv = [[round(v, 4) for v in p] for p in cmds.getAttr(s + ".cv[0][*]")]
out_rng = cmds.getAttr(s + ".minMaxRangeU")[0]
