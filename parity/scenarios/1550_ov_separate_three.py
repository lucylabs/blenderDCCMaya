"""Mesh > Separate (polySeparate) of three combined spheres with history: part names and hierarchy."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Mesh/Separate']}

import maya.cmds as cmds

cs = [cmds.polySphere(n="s%d" % i, sx=6, sy=4)[0] for i in range(3)]
for i, c in enumerate(cs):
    cmds.move(i * 3, 0, 0, c)
u = cmds.polyUnite(cs, n="comb")[0]
out_parts = cmds.polySeparate(u)
out_parent = cmds.listRelatives(out_parts[0], parent=True)
