"""Surfaces > Duplicate NURBS Patch (duplicateSurface) of one patch of a 2x2 NURBS plane."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Surfaces/Duplicate NURBS Patch']}

import maya.cmds as cmds

srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), w=4, u=2, v=2)[0]
out_res = cmds.duplicateSurface(srf + ".sf[0][0]", ch=True)
