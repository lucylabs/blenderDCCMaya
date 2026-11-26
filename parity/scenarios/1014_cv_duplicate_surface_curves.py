"""Curves > Duplicate Surface Curves (duplicateCurve) of a NURBS plane's isoparm u=0.5."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Curves/Duplicate Surface Curves']}

import maya.cmds as cmds

srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), w=4, u=2, v=2)[0]
cmds.move(0, 1, 0, srf)
out_res = cmds.duplicateCurve(srf + ".u[0.5]", ch=True, rn=False, local=False)
