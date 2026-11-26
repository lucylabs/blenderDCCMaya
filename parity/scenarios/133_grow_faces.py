"""Select > Grow (GrowPolygonSelectionRegion) twice from one inner face of a 4x4 plane."""
PARITY = {"issues": [455, 322], "tol": {}}

import maya.cmds as cmds

import maya.mel as mel

plane = cmds.polyPlane(w=4, h=4, sx=4, sy=4)[0]
cmds.select(plane + ".f[5]")
mel.eval("GrowPolygonSelectionRegion")
out_grow1 = cmds.ls(sl=True, fl=True)
mel.eval("GrowPolygonSelectionRegion")
out_grow2 = cmds.ls(sl=True, fl=True)
