"""Mesh > Smooth (polySmooth -dv 2 -keepBorder 0) on a plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Smooth']}

import maya.cmds as cmds

p = cmds.polyPlane(w=2, h=2, sx=2, sy=2, n="pl")[0]
cmds.polySmooth(p, divisions=2, keepBorder=False)
