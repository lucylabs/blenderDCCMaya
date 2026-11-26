"""Mesh > Booleans > Split Edges (polyCBoolOp -op 7) cube with a cylinder."""
PARITY = {'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Mesh/Booleans/Split Edges']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA", w=2, h=2, d=2)[0]
b = cmds.polyCylinder(n="tube", r=0.5, h=3)[0]
cmds.move(0.5, 0, 0, b)
out_node = cmds.polyCBoolOp(a, b, op=7)
