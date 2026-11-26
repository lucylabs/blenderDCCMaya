"""Select > Grow on one inner edge of a 4x4 plane (Maya grows edges by their vertices)."""
PARITY = {"issues": [455], "tol": {}}

import maya.cmds as cmds

import maya.mel as mel

plane = cmds.polyPlane(w=4, h=4, sx=4, sy=4)[0]
cmds.select(plane + ".e[12]")
mel.eval("GrowPolygonSelectionRegion")
out_grow = cmds.ls(sl=True, fl=True)
