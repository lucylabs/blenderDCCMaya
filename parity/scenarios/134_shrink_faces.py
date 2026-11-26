"""Select > Shrink (ShrinkPolygonSelectionRegion) with every face of a 4x4 plane selected: the open border counts as outside."""
PARITY = {"issues": [455], "tol": {}}

import maya.cmds as cmds

import maya.mel as mel

plane = cmds.polyPlane(w=4, h=4, sx=4, sy=4)[0]
cmds.select(plane + ".f[0:15]")
mel.eval("ShrinkPolygonSelectionRegion")
out_shrink = cmds.ls(sl=True, fl=True)
