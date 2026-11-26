"""Mesh Display > Set to Face (polySetToFaceNormal) on a sphere: face normals on every corner."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['normals'], 'menu': ['Mesh Display/Set to Face']}

import maya.cmds as cmds

s = cmds.polySphere(n="ball", sx=8, sy=6)[0]
cmds.polySetToFaceNormal(s)
