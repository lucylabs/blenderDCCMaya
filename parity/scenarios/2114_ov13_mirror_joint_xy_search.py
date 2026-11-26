"""Skeleton > Mirror Skeleton (mirrorJoint -mirrorXY -mirrorBehavior -searchReplace L_ R_)."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Skeleton/Mirror Joints']}

import maya.cmds as cmds

cmds.select(clear=True)
a = cmds.joint(p=(1, 0, 2), n="L_a")
b2 = cmds.joint(p=(2, 1, 3), n="L_b")
out_m = cmds.mirrorJoint(a, mirrorXY=True, mirrorBehavior=True, searchReplace=("L_", "R_"))
out_p = cmds.xform("R_b", q=True, ws=True, t=True)
