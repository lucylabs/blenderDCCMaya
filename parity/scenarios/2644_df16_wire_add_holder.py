"""Deform > Wire > Add Holder (AddHolder): the wire curve, then a holder curve."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Wire/Add Holder']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(n="pl", w=4, h=4, sx=8, sy=8)[0]
w = cmds.curve(n="wireC", d=1, p=[(-2, 0, 0), (2, 0, 0)])
h = cmds.curve(n="holdC", d=1, p=[(-2, 0, 1), (2, 0, 1)])
wd = cmds.wire(p, w=w)[0]
cmds.select(w, h)
mel.eval("AddHolder")
out_bw = cmds.listConnections(wd + ".baseWire", source=True, destination=False)
