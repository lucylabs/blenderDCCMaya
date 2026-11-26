"""Skeleton > Disconnect Joint (disconnectJoint j2): j2 becomes a new root."""
PARITY = {'tol': {}, 'skip': [], 'menu': ['Skeleton/Disconnect Joint']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 2, 1), n="j2")
j3 = cmds.joint(p=(0, 4, 0), n="j3")
cmds.select(clear=True)
out_res = cmds.disconnectJoint(j2)
out_roots = sorted(cmds.ls(type="joint"))
