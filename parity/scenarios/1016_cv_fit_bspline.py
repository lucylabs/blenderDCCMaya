"""Curves > Fit B-spline (fitBspline, tolerance 0.01) on a linear curve."""
PARITY = {'tol': {'pos': 0.001}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Curves/Fit B-spline']}

import maya.cmds as cmds

crv = cmds.curve(n="crv", d=1, p=[(0, 0, 0), (2, 2, 0), (4, -1, 0), (6, 2, 0), (8, 0, 0)])
out_res = cmds.fitBspline(crv, ch=True, tolerance=0.01)
