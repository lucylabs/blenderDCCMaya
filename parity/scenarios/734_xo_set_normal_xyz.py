"""polyNormalPerVertex -xyz 0 1 0 on the top vertices of a cube: a flat-shaded top look (locked)."""
PARITY = {"issues": [342], "tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

m = cmds.polyCube(n='box')[0]
cmds.polyNormalPerVertex(m + '.vtx[2:5]', xyz=(0, 1, 0))
