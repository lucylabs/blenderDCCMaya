"""Mesh > Smooth (polySmooth -method 1: linear, -divisions 1) on a cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Smooth']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polySmooth(b, method=1, divisions=1)
