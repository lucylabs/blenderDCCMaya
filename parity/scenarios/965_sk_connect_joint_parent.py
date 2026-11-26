"""Skeleton > Connect Joint (connectJoint -parentMode) of a second chain's root under j3."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Connect Joint']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 1), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
k1 = cmds.joint(p=(2, 5, 0), n="k1")
cmds.joint(p=(4, 5, 0), n="k2")
cmds.select(clear=True)
cmds.connectJoint(k1, j3, parentMode=True)
out_kids = cmds.listRelatives(j3, children=True)
