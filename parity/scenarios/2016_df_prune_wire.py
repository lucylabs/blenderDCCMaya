"""Deform > Prune Membership > Wire (wire -e -prune) on a plane deformed by a wire."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Prune Membership/Wire']}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="p")[0]
c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
w = cmds.wire(p, wire=c1, dropoffDistance=(0, 0.5), n="wire1")[0]
cmds.wire(w, e=True, prune=True)
cmds.wire(w, e=True, dropoffDistance=(0, 3))
cmds.move(0, 1, 0, c1 + ".cv[1:2]", r=True)
