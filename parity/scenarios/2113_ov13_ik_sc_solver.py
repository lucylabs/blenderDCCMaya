"""Skeleton > Create IK Handle (ikHandle -solver ikSCsolver) on a three-joint chain, handle moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skeleton/Create IK Handle']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 3, 1), n="j2")
j3 = cmds.joint(p=(0, 6, 0), n="j3")
h = cmds.ikHandle(sj=j1, ee=j3, solver="ikSCsolver", n="ik1")[0]
cmds.move(2, 4, 0, h)
out_p = [cmds.xform(j, q=True, ws=True, t=True) for j in (j2, j3)]
