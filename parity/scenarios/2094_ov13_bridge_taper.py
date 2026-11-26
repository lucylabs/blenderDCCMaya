"""Edit Mesh > Bridge (polyBridgeEdge -divisions 3 -taper 0.5) between two cube-face border loops."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit Mesh/Bridge'], 'limit': "Maya's taper on a linear bridge (curveType 0): on this 4-vertex loop only two opposite loop vertices move (ring 1 / 2 / 3: vertices 9 and 11 at 0.5 / 0 / 0.5 of their offset from the centre, 8 and 10 stay), i.e. a one-axis scale across the loop's first-vertex diagonal or a scale of alternate vertices; one sample can't tell them apart (the kit's taper model, fitted to the curveType 1 / 2 sweeps 1043-1052, is an isotropic ring scale and leaves linear bridges untapered)"}

import maya.cmds as cmds

a = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n="pa")[0]
b = cmds.polyPlane(w=1, h=1, sx=1, sy=1, n="pb")[0]
cmds.move(0, 3, 0, b)
m = cmds.polyUnite(a, b, ch=False, n="m")[0]
cmds.polyBridgeEdge(m + ".e[0:7]", divisions=3, taper=0.5)
out_f = cmds.polyEvaluate(m, f=True)
