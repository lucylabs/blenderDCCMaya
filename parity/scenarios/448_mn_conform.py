"""Mesh Display > Conform (polyNormal -nm 2) after one cube face was reversed: face vertex order and normals."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

c = cmds.polyCube(n="c")[0]
cmds.polyNormal(c + ".f[1]", normalMode=0, userNormalMode=0, ch=1)
out_node = cmds.polyNormal(c, normalMode=2, userNormalMode=0, ch=1)
