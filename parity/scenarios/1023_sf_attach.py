"""Surfaces > Attach (attachSurface, default blend) of two adjacent NURBS planes."""
PARITY = {'tol': {'pos': 0.001}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Surfaces/Attach']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="a", ax=(0, 1, 0), w=2, u=2, v=2)[0]
b = cmds.nurbsPlane(n="b", ax=(0, 1, 0), w=2, u=2, v=2)[0]
cmds.move(2, 0, 0, b)
out_res = cmds.attachSurface(a, b, ch=True, rpo=True)
