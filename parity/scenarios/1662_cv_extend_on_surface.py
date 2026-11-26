"""Curves > Extend > Extend Curve On Surface (extendCurve on a curve on surface, distance 0.5)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'accepted': "Parent only: Maya keeps a curve on surface (and its group) under the surface *shape*; a Blender object can only be parented to an object, so ours sits under the surface transform (as 640)", 'accepted_skip': {'parents': {'curve1': ['srfA', 'srfAShape']}}, 'menu': ['Curves/Extend/Extend Curve On Surface'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
c = cmds.curveOnSurface(a, uv=[(0.2, 0.2), (0.4, 0.5), (0.6, 0.5), (0.8, 0.2)], d=3)
out_n = cmds.extendCurve(c, cos=1, distance=0.5, ch=True)
out_crv = sorted(cmds.ls(type="nurbsCurve"))
