"""Surfaces > Project Curve on Surface (projectCurve, view direction off: surface normal) of a circle onto a plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'accepted': "Parent only: Maya keeps a curve on surface (and its group) under the surface *shape*; a Blender object can only be parented to an object, so ours sits under the surface transform (as 640)", 'accepted_skip': {'parents': {'projectionCurve1': ['srfA', 'srfAShape']}}, 'menu': ['Surfaces/Project Curve on Surface'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
c = cmds.circle(n="ring", nr=(0, 1, 0), r=1)[0]
cmds.move(0, 2, 0, c)
out_n = cmds.projectCurve(c, a, direction=(0, -1, 0), un=False, ch=True)
out_crv = sorted(cmds.ls(type="nurbsCurve"))
