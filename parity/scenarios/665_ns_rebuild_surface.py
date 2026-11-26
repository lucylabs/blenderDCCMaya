"""Surfaces > Rebuild (rebuildSurface -su 4 -sv 4 -du 3 -dv 3, menu defaults) of a NURBS sphere."""
PARITY = {'limit': "rebuildSurface = Maya's surface refit: on a NURBS sphere Maya leaves CVs off the symmetry planes (cv 15 y -0.0009, cv 12 z -0.003 where the exact sphere is symmetric), i.e. an internal asymmetric sampling (probes p09-p13 found no fit that reproduces it)", "issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

s = cmds.sphere(n='ball')[0]
cmds.rebuildSurface(s, ch=True, rpo=True, rt=0, end=1, kr=0, kcp=False, kc=False, su=4, du=3, sv=4, dv=3, tol=0.01, fr=0, dir=2)
out_spans = cmds.getAttr(s + '.spansUV')[0]
