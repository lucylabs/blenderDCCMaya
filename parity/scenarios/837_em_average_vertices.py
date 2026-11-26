"""Edit Mesh > Average Vertices (polyAverageVertex -iterations 10) on all vertices of a 2x2x2 cube."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit Mesh/Average Vertices']}

import maya.cmds as cmds

c = cmds.polyCube(n="box", sx=2, sy=2, sz=2)[0]
out_node = cmds.polyAverageVertex(c + ".vtx[*]", iterations=10, ch=True)
