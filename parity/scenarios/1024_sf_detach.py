"""Surfaces > Detach (detachSurface, keep both) at u=0.5 of a NURBS plane."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Surfaces/Detach']}

import maya.cmds as cmds

srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), w=4, u=4, v=2)[0]
out_res = cmds.detachSurface(srf + ".u[0.5]", ch=True, rpo=True)
