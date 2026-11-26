"""Birail 2 (doubleProfileBirailSurface): two profiles (arc and flat) at the rail ends."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

r1 = cmds.curve(d=1, p=[(0, 0, 0), (0, 0, 10)], n='rail1')
r2 = cmds.curve(d=1, p=[(4, 0, 0), (4, 0, 10)], n='rail2')
p1 = cmds.curve(d=3, p=[(0, 0, 0), (1, 2, 0), (3, 2, 0), (4, 0, 0)], n='prof1')
p2 = cmds.curve(d=3, p=[(0, 0, 10), (1, 0.5, 10), (3, 0.5, 10), (4, 0, 10)], n='prof2')
out_nodes = cmds.doubleProfileBirailSurface(p1, p2, r1, r2, ch=True, po=0, tm=1, tp1=1, tp2=1, bl=0.5)
