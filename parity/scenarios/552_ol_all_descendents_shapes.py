"""listRelatives -allDescendents on a group of two cubes: shapes included; -type mesh; -fullPath."""
PARITY = {"tol": {}, "skip": ["uvs"]}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
g = cmds.group(a, b, n="grp")
out_ad = cmds.listRelatives(g, allDescendents=True)
out_mesh = cmds.listRelatives(g, allDescendents=True, type="mesh")
out_full = cmds.listRelatives(g, allDescendents=True, type="transform", fullPath=True)
