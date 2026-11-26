"""Surfaces > Intersect (intersect) of a NURBS plane and sphere: curves on both surfaces."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'accepted': "Parent only: Maya keeps a curve on surface (and its group) under the surface *shape*; a Blender object can only be parented to an object, so ours sits under the surface transform (as 640)", 'accepted_skip': {'parents': {'intersectionCurve1': ['srfA', 'srfAShape']}}, 'limit': "intersect = Maya's tolerance refit of the intersection: on this plane / sphere the result has the isoparm's Bezier joints (13 CVs, 10 spans, two halves, every 3rd CV on the circle) but its inner CVs are not the exact meridian's (CV1 (1, 0.25902) vs 0.25510; CV2 - CV3 = (0.1819, -0.1835), not along the circle's tangent), so they come from a fit; ours is the exact isoparm in Bezier form (CVs within 0.0039 cm), names, group, counts and directions match", 'menu': ['Surfaces/Intersect'], 'dump': ['nurbs']}

import maya.cmds as cmds

a = cmds.nurbsPlane(n="srfA", ax=(0, 1, 0), w=4, u=2, v=2)[0]
s = cmds.sphere(n="ball", r=1)[0]
out_n = cmds.intersect(a, s, fs=True, ch=True)
out_crv = sorted(cmds.ls(type="nurbsCurve"))
