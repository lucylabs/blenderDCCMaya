"""Deform > Wire (wire -w curve, dropoff distance 2) on a subdivided plane; the curve's middle CVs moved up."""
PARITY = {"tol": {"pos": 1e-3}, "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=8, sy=8, n="p")[0]
crv = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="wire_crv")
w = cmds.wire(p, wire=crv, dropoffDistance=(0, 2))[0]
cmds.move(0, 1, 0, crv + ".cv[1:2]", r=True)
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (p, i), world=True) for i in (40, 36, 4)]
