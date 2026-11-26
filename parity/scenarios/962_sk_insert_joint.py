"""Skeleton > Insert Joints (insertJoint) under j1: a joint halfway to j2."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Insert Joints']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 1), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
out_new = cmds.insertJoint(j1)
out_kids = cmds.listRelatives(j1, children=True)
