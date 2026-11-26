"""Deform > Wire (wire -dropoffDistance 0 3) on a plane, curve CV moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Wire']}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=8, sy=8, n="p")[0]
c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
cmds.wire(p, wire=c1, dropoffDistance=(0, 3))
cmds.move(0, 1, 0, c1 + ".cv[1:2]", r=True)
