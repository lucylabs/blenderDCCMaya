"""Deform > Wire > Remove (RemoveWire: performWireRemove) the second of two wire curves."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Wire/Remove']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(w=4, h=4, sx=8, sy=8, n="p")[0]
c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
c2 = cmds.curve(p=[(-2, 0, 1.5), (-0.7, 0, 1.5), (0.7, 0, 1.5), (2, 0, 1.5)], degree=3, n="c2")
w = cmds.wire(p, wire=c1, dropoffDistance=(0, 1))[0]
cmds.wire(w, e=True, wire=c2)
cmds.select(c2)
mel.eval("RemoveWire")
cmds.move(0, 1, 0, c2 + ".cv[1:2]", r=True)
out_wires = cmds.wire(w, q=True, wire=True)
out_pt = [cmds.pointPosition("%s.vtx[%d]" % (p, i), world=True) for i in (40, 58, 4)]
