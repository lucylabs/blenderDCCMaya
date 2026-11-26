"""Edit Mesh > Average Vertices (10 iterations) on one raised vertex of a 4x4 plane."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit Mesh/Average Vertices']}

import maya.cmds as cmds

g = cmds.polyPlane(n="grid", w=4, h=4, sx=4, sy=4)[0]
cmds.move(0, 2, 0, g + ".vtx[12]", relative=True)
out_node = cmds.polyAverageVertex(g + ".vtx[12]", iterations=10, ch=True)
out_p = cmds.pointPosition(g + ".vtx[12]", world=True)
