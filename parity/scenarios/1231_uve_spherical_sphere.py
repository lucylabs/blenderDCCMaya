"""UV Editor > Create > Spherical (polySphericalProjection) on a sphere."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['UV Editor/Create/Spherical', 'UV/Spherical'], 'accepted': "Pole triangles' u (and so the UV count) not compared, as in 95: Maya's pole u is atan2 of the pole minus the float32 projection centre (rounding noise); the kit puts a pole at its face's mid-u; every other corner is exact", 'accepted_skip': {'face_uvs': {'ballShape': [72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95]}, 'outputs': ['out_n']}}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=12, sy=8)[0]
out_node = cmds.polySphericalProjection(s + ".f[*]")
out_n = cmds.polyEvaluate(s, uvcoord=True)
