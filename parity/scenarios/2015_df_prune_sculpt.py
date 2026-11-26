"""Deform > Prune Membership > Sculpt (sculpt -e -prune) on a sphere's sculpt deformer."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'limit': "Maya's Sculpt stretch mapping is not identified (473 LIMIT, probes/p54, p60, a62, a63): Maya puts every point at radius + maxDisplacement (3.5 cm) from the sculptor, vertex 19 (-1, 0, 0) -> (3.5, 0, 0). Prune keeps all 42 weight-1 points like Maya (every point moves in Maya's result); names, sculptor and stretch origin match", 'menu': ['Deform/Prune Membership/Sculpt']}

import maya.cmds as cmds

b = cmds.polySphere(n="ball", sx=8, sy=6)[0]
sc = cmds.sculpt(b, n="sc1")
cmds.move(3, 0, 0, sc[1])
cmds.sculpt(sc[0], e=True, prune=True)
cmds.sculpt(sc[0], e=True, dropoffDistance=4)
cmds.move(1.5, 0, 0, sc[1])
