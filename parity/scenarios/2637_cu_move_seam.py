"""Curves > Move Seam (MoveCurveSeam) of a circle to the curve point u[2]."""
PARITY = {'tol': {'pos': 0.001}, 'skip': ['uvs'], 'menu': ['Curves/Move Seam']}

import maya.cmds as cmds
import maya.mel as mel

c = cmds.circle(n="ring", nr=(0, 1, 0))[0]
cmds.select(c + ".u[2]")
mel.eval("MoveCurveSeam")
out_cv = [[round(v, 4) for v in p] for p in cmds.getAttr(c + ".cv[*]")]
