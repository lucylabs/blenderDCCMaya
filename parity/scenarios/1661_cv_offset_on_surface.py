"""Curves > Offset > Offset Curve On Surface (offsetCurveOnSurface -distance 0.3) of a curve on a plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'accepted': "Parent only: Maya keeps a curve on surface (and its group) under the surface *shape*; a Blender object can only be parented to an object, so ours sits under the surface transform (as 640)", 'accepted_skip': {'parents': {'curve1': ['srfA', 'srfAShape'], 'offsetNurbsCos1': ['srfA', 'srfAShape']}}, 'limit': "offsetCurveOnSurface = Maya's tolerance refit (as offsetCurve 625): the one-span curve gives a two-span result (5 CVs); ours interpolates the offset points at the curve's Greville parameters (1 span, 4 CVs). Names, parent surface, side (n x tangent) and the outputs match", 'menu': ['Curves/Offset/Offset Curve On Surface'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
c = cmds.curveOnSurface(a, uv=[(0.2, 0.2), (0.4, 0.5), (0.6, 0.5), (0.8, 0.2)], d=3)
out_n = cmds.offsetCurveOnSurface(c, distance=0.3, ch=True)
out_crv = sorted(cmds.ls(type="nurbsCurve"))
