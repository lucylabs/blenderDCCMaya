"""UV > Spherical (polySphericalProjection) on every face of a 8x6 sphere."""
PARITY = {"issues": [442], "tol": {}, "skip": ["edge_ids"], "accepted": "Pole triangles' u not compared: Maya's pole u is atan2 of the pole minus the projection centre, the float32 bbox centre (5.96e-8, 0, 2.98e-8), i.e. rounding noise (u = (atan2(-2, -1) + 90 deg) / 180 = -0.1476, the next corner shifted by the period to follow it); the kit puts a pole at its face's mid-u; every other corner is exact", "accepted_skip": {"face_uvs": {"pSphereShape1": [32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47]}}}

import maya.cmds as cmds

ball = cmds.polySphere(sx=8, sy=6)[0]
out_node = cmds.polySphericalProjection(ball + ".f[*]", ch=1)
