"""Convert Selection > To Vertices (polyListComponentConversion -ff -tv) of two cube faces, then select them."""
PARITY = {"issues": [507], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

cube = cmds.polyCube()[0]
out_vtx = cmds.ls(cmds.polyListComponentConversion(cube + ".f[0]", cube + ".f[1]", fromFace=True, toVertex=True), fl=True)
cmds.select(out_vtx)
out_sel = cmds.ls(sl=True, fl=True)
