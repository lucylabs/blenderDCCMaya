"""Mesh Display > Reverse on two selected faces of a cube (polyNormal -nm 0): face vertex order and normals."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["normals"]}

import maya.cmds as cmds

c = cmds.polyCube(n="c")[0]
out_node = cmds.polyNormal(c + ".f[0]", c + ".f[4]", normalMode=0, userNormalMode=0, ch=1)
