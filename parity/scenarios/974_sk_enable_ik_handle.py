"""Skeleton > Enable Selected IK Handles (ikHandle -edit -enableHandles) after disabling."""
PARITY = {'tol': {'pos': 0.001, 'angle': 0.01, 'out': 0.001}, 'skip': [], 'menu': ['Skeleton/Enable Selected IK Handles']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 1), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
ik = cmds.ikHandle(sj=j1, ee=j3, n="ikh")[0]
cmds.select(ik)
cmds.ikHandle(edit=True, disableHandles=True)
cmds.move(1, 3, 0, ik)
cmds.ikHandle(edit=True, enableHandles=True)
out_tip = cmds.xform(j3, q=True, ws=True, t=True)
