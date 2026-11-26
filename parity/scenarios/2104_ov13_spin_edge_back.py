"""Edit Mesh > Spin Edge Backward (polySpinEdge -offset -1) of a plane's inner edge."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Spin Edge Backward']}

import maya.cmds as cmds

p = cmds.polyPlane(w=4, h=4, sx=4, sy=4, n="pl")[0]
cmds.polySpinEdge(p + ".e[5]", offset=-1)
