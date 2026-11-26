"""Surfaces > Open/Close (closeSurface, direction U, blend) on an open NURBS cylinder."""
PARITY = {'tol': {'pos': 0.001}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Surfaces/Open/Close']}

import maya.cmds as cmds

srf = cmds.nurbsPlane(n="srf", ax=(0, 1, 0), w=4, u=4, v=2)[0]
cmds.move(0, 1, 0, srf + ".cv[6][*]", relative=True)
out_res = cmds.closeSurface(srf, ch=True, ps=0, rpo=True)
