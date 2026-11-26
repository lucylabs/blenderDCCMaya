"""Edit > Duplicate names: box_01 -> box_02, arm -> arm1, leg5 -> leg6, pCube1 -> pCube2 (with pCube2 taken)."""
PARITY = {"issues": [], "tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="box_01")[0]
b = cmds.polyCube(n="arm")[0]
c = cmds.polyCube(n="leg5")[0]
d = cmds.polyCube()[0]
e = cmds.polyCube()[0]
out_names = [cmds.duplicate(x)[0] for x in (a, b, c, d)]
out_again = cmds.duplicate(a)[0]
