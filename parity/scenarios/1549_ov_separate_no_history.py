"""Mesh > Separate without history (polySeparate -ch 0) of three combined cubes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Separate']}

import maya.cmds as cmds

cs = [cmds.polyCube(n="c%d" % i)[0] for i in range(3)]
for i, c in enumerate(cs):
    cmds.move(i * 2, 0, 0, c)
u = cmds.polyUnite(cs, n="comb", ch=False)[0]
out_parts = cmds.polySeparate(u, ch=False)
