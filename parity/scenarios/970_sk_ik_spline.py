"""Skeleton > Create IK Spline Handle (ikHandle -solver ikSplineSolver, auto curve) on a 4-joint chain."""
PARITY = {'tol': {'pos': 0.001}, 'skip': [], 'dump': ['nurbs'], 'menu': ['Skeleton/Create IK Spline Handle']}

import maya.cmds as cmds

cmds.select(clear=True)
js = [cmds.joint(p=(0, 2 * i, 0), n="s%d" % i) for i in range(4)]
cmds.select(clear=True)
out_ik = cmds.ikHandle(sj=js[0], ee=js[3], solver="ikSplineSolver", n="spik")
cmds.move(2, 0, 0, out_ik[2] + ".cv[3]", relative=True)
out_tip = cmds.xform(js[3], q=True, ws=True, t=True)
