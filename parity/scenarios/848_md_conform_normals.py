"""Mesh Display > Conform (polyNormal -normalMode 2) after one face of a cube was reversed."""
PARITY = {'tol': {}, 'skip': [], 'dump': ['normals'], 'menu': ['Mesh Display/Conform']}

import maya.cmds as cmds

c = cmds.polyCube(n="box")[0]
cmds.polyNormal(c + ".f[2]", normalMode=0, userNormalMode=0)
cmds.polyNormal(c, normalMode=2, userNormalMode=0)
