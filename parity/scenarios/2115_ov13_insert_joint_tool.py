"""Skeleton > Insert Joint (insertJoint) between two joints, then moved."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skeleton/Insert Joints']}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="j1")
j2 = cmds.joint(p=(0, 4, 0), n="j2")
nj = cmds.insertJoint(j1)
cmds.joint(nj, e=True, component=True, p=(0, 2, 1))
out_c = cmds.listRelatives(j1, children=True)
out_p = cmds.xform(nj, q=True, ws=True, t=True)
