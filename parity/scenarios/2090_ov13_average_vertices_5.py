"""Mesh > Smooth > Average Vertices (polyAverageVertex -iterations 5) on a deformed plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Average Vertices']}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]
cmds.move(0, 1, 0, p + ".vtx[12]", r=True)
cmds.polyAverageVertex(p + ".vtx[6:18]", iterations=5)
