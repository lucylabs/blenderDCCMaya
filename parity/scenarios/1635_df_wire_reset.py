"""Deform > Wire > Reset (ResetWire: performWireReset) after moving the wire curve's CVs."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Wire/Reset']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(w=4, h=4, sx=8, sy=8, n="p")[0]
c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
c2 = cmds.curve(p=[(-2, 0, 1.5), (-0.7, 0, 1.5), (0.7, 0, 1.5), (2, 0, 1.5)], degree=3, n="c2")
w = cmds.wire(p, wire=c1, dropoffDistance=(0, 1))[0]
cmds.move(0, 1, 0, c1 + ".cv[1:2]", r=True)
cmds.select(c1)
mel.eval("ResetWire")
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (p, i), world=True) for i in (40, 58, 4)]
