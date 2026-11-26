"""Select > Grow on one inner vertex of a 4x4 plane, then Shrink back."""
PARITY = {"issues": [455], "tol": {}}

import maya.cmds as cmds

import maya.mel as mel

plane = cmds.polyPlane(w=4, h=4, sx=4, sy=4)[0]
cmds.select(plane + ".vtx[12]")
mel.eval("GrowPolygonSelectionRegion")
out_grow = cmds.ls(sl=True, fl=True)
mel.eval("ShrinkPolygonSelectionRegion")
out_shrink = cmds.ls(sl=True, fl=True)
