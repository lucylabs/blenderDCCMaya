"""Smooth Mesh Preview levels: displaySmoothness -po 3, then smoothLevel 3 on the shape (Page Up); the shape's
polySmooth-free counts stay those of the cage."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
shp = cmds.listRelatives(a, shapes=True)[0]
cmds.displaySmoothness(a, polygonObject=3)
cmds.setAttr(shp + ".smoothLevel", 3)
out_level = cmds.getAttr(shp + ".smoothLevel")
out_counts = cmds.polyEvaluate(a, vertex=True, face=True)
