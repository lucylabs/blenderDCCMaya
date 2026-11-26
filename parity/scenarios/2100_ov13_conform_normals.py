"""Mesh Display > Conform (polyNormal -normalMode 2) after reversing two faces."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh Display/Conform'], 'dump': ['normals']}

import maya.cmds as cmds

b = cmds.polyCube(n="box")[0]
cmds.polyNormal(b + ".f[0]", b + ".f[1]", normalMode=0)
cmds.polyNormal(b, normalMode=2)
