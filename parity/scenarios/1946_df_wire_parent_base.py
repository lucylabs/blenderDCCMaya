"""Deform > Wire > Parent Base Wire (ParentBaseWire, defaults: group the wire and its base) of a selected wire curve."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Deform/Wire/Parent Base Wire']}

import maya.cmds as cmds
import maya.mel as mel

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="p")[0]
c1 = cmds.curve(p=[(-2, 0, 0), (-0.7, 0, 0), (0.7, 0, 0), (2, 0, 0)], degree=3, n="c1")
w = cmds.wire(p, wire=c1, n="wire1")[0]
cmds.select(c1)
mel.eval("ParentBaseWire")
out_par = [cmds.listRelatives(n, parent=True) for n in (c1, "c1BaseWire")]
out_sel = cmds.ls(sl=True)
