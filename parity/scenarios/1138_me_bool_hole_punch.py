"""Mesh > Booleans > Hole Punch (polyCBoolOp -op 5) cube with a cylinder."""
PARITY = {'limit': 'Maya keeps a face touching itself at a vertex; Blender splits it in two', 'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Mesh/Booleans/Hole Punch']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA", w=2, h=2, d=2)[0]
b = cmds.polyCylinder(n="tube", r=0.5, h=3)[0]
cmds.move(0.5, 0, 0, b)
out_node = cmds.polyCBoolOp(a, b, op=5)
