"""Mesh > Booleans > Slice (polyCBoolOp -op 4) cube with a cylinder."""
PARITY = {'limit': "boolean face-order ties decided by Maya's float32 vertex noise (face order rule otherwise matched)", 'tol': {}, 'skip': ['uvs', 'points'], 'menu': ['Mesh/Booleans/Slice']}

import maya.cmds as cmds

a = cmds.polyCube(n="boxA", w=2, h=2, d=2)[0]
b = cmds.polyCylinder(n="tube", r=0.5, h=3)[0]
cmds.move(0.5, 0, 0, b)
out_node = cmds.polyCBoolOp(a, b, op=4)
