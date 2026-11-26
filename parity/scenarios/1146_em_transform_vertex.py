"""Edit Mesh > Transform (polyMoveVertex) on two vertices: translate (0.5, 1, 0)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Edit Mesh/Transform']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
out_node = cmds.polyMoveVertex(c + ".vtx[2:3]", translate=(0.5, 1, 0))
