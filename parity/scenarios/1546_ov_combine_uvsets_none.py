"""Mesh > Combine, Merge UV Sets: Do not merge (polyUnite -mergeUVSets 0) of two cubes."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Mesh/Combine'], 'dump': ['uv_sets']}

import maya.cmds as cmds

a = cmds.polyCube(n="a")[0]
b = cmds.polyCube(n="b")[0]
cmds.move(2, 0, 0, b)
out_u = cmds.polyUnite(a, b, mergeUVSets=0, n="comb")
out_sets = cmds.polyUVSet(out_u[0], q=True, allUVSets=True)
