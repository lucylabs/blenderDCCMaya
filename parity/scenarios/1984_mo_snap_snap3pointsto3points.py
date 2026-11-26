"""Modify > Snap Align Objects > 3 Points to 3 Points (Snap3PointsTo3Points) with the points picked in order."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Modify/Snap Align Objects/3 Points to 3 Points']}

import maya.cmds as cmds
import maya.mel as mel

cmds.selectPref(trackSelectionOrder=True)
a = cmds.polyCube(n="a")[0]
b = cmds.polyCube(n="b")[0]
cmds.move(3, 1, 0, b)
cmds.rotate(0, 30, 20, b)
cmds.select(clear=True)
for p in ('a.vtx[0]', 'a.vtx[1]', 'a.vtx[2]', 'b.vtx[6]', 'b.vtx[7]', 'b.vtx[4]'):
    cmds.select(p, add=True)
mel.eval("Snap3PointsTo3Points")
out_t = cmds.getAttr(a + ".translate")
out_r = cmds.getAttr(a + ".rotate")
