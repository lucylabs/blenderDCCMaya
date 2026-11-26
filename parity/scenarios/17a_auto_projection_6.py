"""UV > Automatic as the menu echoes it (polyAutoProjection, 6 planes) on all faces of a 3 x 2 x 1 box."""
PARITY = {"issues": [488], "tol": {}}

import maya.cmds as cmds

cube = cmds.polyCube(w=3, h=2, d=1)[0]
out_node = cmds.polyAutoProjection(cube + ".f[0:5]", lm=0, pb=0, ibd=1, cm=0, l=2, sc=1, o=1, p=6, ps=0.2, ws=0)
