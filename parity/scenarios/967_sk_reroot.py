"""Skeleton > Reroot Skeleton (reroot j2): j2 becomes the root."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Reroot Skeleton']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 1), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
cmds.reroot(j2)
out_parent_j1 = cmds.listRelatives(j1, parent=True)
out_parent_j2 = cmds.listRelatives(j2, parent=True)
