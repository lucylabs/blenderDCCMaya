"""Mesh Display > Reverse (polyNormal -normalMode 0) of two cube faces."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Reverse'], 'dump': ['normals']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyNormal(b + ".f[0]", b + ".f[1]", normalMode=0)
