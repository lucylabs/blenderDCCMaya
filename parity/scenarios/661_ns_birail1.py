"""Surfaces > Birail > Birail 1 (singleProfileBirailSurface): one profile between two straight rails."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

r1 = cmds.curve(d=1, p=[(0, 0, 0), (0, 0, 10)], n='rail1')
r2 = cmds.curve(d=1, p=[(4, 0, 0), (4, 0, 10)], n='rail2')
pr = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)], n='prof')
out_nodes = cmds.singleProfileBirailSurface(pr, r1, r2, ch=True, po=0, tm=1, tp1=1)
