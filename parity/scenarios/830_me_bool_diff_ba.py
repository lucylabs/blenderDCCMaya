"""Mesh > Booleans > Difference (B - A): polyCBoolOp difference with the second-selected mesh first."""
PARITY = {'tol': {}, 'skip': ['points', 'uvs', 'edge_ids'], 'menu': ['Mesh/Booleans/Difference (B - A)']}

import maya.cmds as cmds

a = cmds.polyCube(n="A", w=2, h=2, d=2)[0]
b = cmds.polyCube(n="B")[0]
cmds.move(1, 0.5, 0, b)
out_res = cmds.polyCBoolOp(b, a, op=2, n="boolBA")
