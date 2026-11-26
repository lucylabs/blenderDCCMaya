"""Edit Mesh > Spin Edge Backward (polySpinEdge -offset -1) on an inner edge of a 2x2 plane."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Spin Edge Backward']}

import maya.cmds as cmds

p = cmds.polyPlane(n="p", w=2, h=2, sx=2, sy=2)[0]
out_node = cmds.polySpinEdge(p + ".e[7]", offset=-1)
out_f = cmds.polyInfo(p + ".f[*]", faceToVertex=True)
