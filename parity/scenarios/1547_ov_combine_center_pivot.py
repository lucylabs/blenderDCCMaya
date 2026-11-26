"""Mesh > Combine, Pivot Location Center (polyUnite -centerPivot) of two moved cubes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Combine']}

import maya.cmds as cmds

a = cmds.polyCube(n="a")[0]
b = cmds.polyCube(n="b")[0]
cmds.move(4, 0, 0, b)
out_u = cmds.polyUnite(a, b, centerPivot=True, n="comb")
out_rp = cmds.xform(out_u[0], q=True, ws=True, rp=True)
