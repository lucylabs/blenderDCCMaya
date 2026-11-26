"""Surfaces > Boundary (boundary, menu defaults) of four curves meeting at corners."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

e1 = cmds.curve(d=1, p=[(0, 0, 0), (4, 0, 0)], n='e1')
e2 = cmds.curve(d=3, p=[(4, 0, 0), (5, 1, 1.5), (5, 1, 2.5), (4, 0, 4)], n='e2')
e3 = cmds.curve(d=1, p=[(4, 0, 4), (0, 0, 4)], n='e3')
e4 = cmds.curve(d=1, p=[(0, 0, 4), (0, 0, 0)], n='e4')
out_nodes = cmds.boundary(e1, e2, e3, e4, ch=True, po=0, order=True, ept=0.01, ep=0)
