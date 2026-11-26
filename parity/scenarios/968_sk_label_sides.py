"""Skeleton > Joint Labelling > Label Left / Right / Center / None (joint side attribute)."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Joint Labelling/Add Joint Labels/Label Left', 'Skeleton/Joint Labelling/Add Joint Labels/Label Right', 'Skeleton/Joint Labelling/Add Joint Labels/Label Center', 'Skeleton/Joint Labelling/Add Joint Labels/Label None']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 1), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
k = cmds.joint(p=(3, 0, 0), n="k")
cmds.select(clear=True)
for j, side in ((j1, 0), (j2, 1), (j3, 2), (k, 3)):
    cmds.setAttr(j + ".side", side)
out_sides = [cmds.getAttr(j + ".side") for j in (j1, j2, j3, k)]
