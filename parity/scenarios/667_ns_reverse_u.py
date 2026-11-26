"""Surfaces > Reverse Direction (reverseSurface -d 0, U) of a 3 x 2-span NURBS plane (CV order flips in U)."""
PARITY = {"issues": [114, 138], "tol": {}, "dump": ["nurbs"], "skip": ["uvs"]}

import maya.cmds as cmds

p = cmds.nurbsPlane(ax=(0, 1, 0), w=4, u=3, v=2, n='pl')[0]
cmds.reverseSurface(p, d=0, ch=True, rpo=True)
out_range = cmds.getAttr(p + '.minMaxRangeU')[0]
