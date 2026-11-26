"""Deform > Wire > Show Base Wire (ShowBaseWire) of a selected wire curve."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Wire/Show Base Wire']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="p")[0]
c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
w = cmds.wire(p, wire=c1, n="wire1")[0]
cmds.select(c1)
mel.eval("ShowBaseWire")
out_vis = cmds.getAttr("c1BaseWire.visibility")
out_sel = sorted(cmds.ls(sl=True))
