"""Constrain > Point On Poly (pointOnPolyConstraint) of a locator to vertex 2 of a moved plane."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Constrain/Point On Poly']}

import maya.cmds as cmds

p = cmds.polyPlane(n="p", w=4, h=4, sx=2, sy=2)[0]
cmds.move(1, 2, 0, p)
loc = cmds.spaceLocator(n="loc")[0]
out_con = cmds.pointOnPolyConstraint(p + ".vtx[2]", loc)
out_p = cmds.xform(loc, q=True, ws=True, t=True)
