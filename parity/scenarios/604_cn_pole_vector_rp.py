"""IK RP handle + poleVectorConstraint: moving the pole locator flips the elbow plane; elbow world position."""
PARITY = {"issues": [106], "tol": {"pos": 1e-3, "angle": 1e-2}}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0), n="hip")
j2 = cmds.joint(p=(0, -4, 0.5), n="knee")
j3 = cmds.joint(p=(0, -8, 0), n="ankle")
ik = cmds.ikHandle(startJoint=j1, endEffector=j3, solver="ikRPsolver", n="leg_ik")[0]
pv = cmds.spaceLocator(n="leg_pv")[0]
cmds.move(3, -4, 2, pv)
pvc = cmds.poleVectorConstraint(pv, ik)[0]
cmds.move(0, -7, 1, ik)
out_pvc = [pvc, cmds.nodeType(pvc)]
out_knee = cmds.xform(j2, q=True, ws=True, t=True)
out_pole = cmds.getAttr(ik + ".poleVector")
