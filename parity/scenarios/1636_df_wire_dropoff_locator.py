"""Deform > Wire > Wire Dropoff Locator (WireDropoffLocator) at the wire curve's middle point, envelope 0."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Wire/Wire Dropoff Locator']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(w=4, h=4, sx=8, sy=8, n="p")[0]
c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
c2 = cmds.curve(p=[(-2, 0, 1.5), (-0.7, 0, 1.5), (0.7, 0, 1.5), (2, 0, 1.5)], degree=3, n="c2")
w = cmds.wire(p, wire=c1, dropoffDistance=(0, 1))[0]
cmds.select(c1 + ".u[0.5]")
mel.eval("WireDropoffLocator")
out_locs = cmds.ls(type="dropoffLocator")
out_kids = cmds.listRelatives(c1, children=True)
