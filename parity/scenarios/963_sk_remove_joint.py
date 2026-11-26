"""Skeleton > Remove Joints (removeJoint j2): j3 reparented to j1, world position kept."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Remove Joints']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 1), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
cmds.removeJoint(j2)
out_kids = cmds.listRelatives(j1, children=True)
out_p = cmds.xform(j3, q=True, ws=True, t=True)
