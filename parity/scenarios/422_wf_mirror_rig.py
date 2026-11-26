"""Workflow: mirror an arm rig. Left arm chain (L_ prefix), mirrorJoint across YZ with behavior and L_ -> R_,
IK RP on both sides, both handles moved, joint positions sampled."""
PARITY = {"tol": {}}

import maya.cmds as cmds

cmds.select(clear=True)
a = cmds.joint(p=(1, 10, 0), n="L_shoulder")
b = cmds.joint(p=(4, 10, -0.5), n="L_elbow")
c = cmds.joint(p=(7, 10, 0), n="L_wrist")
cmds.joint(a, e=True, orientJoint="xyz", secondaryAxisOrient="yup", children=True, zeroScaleOrient=True)
out_mirror = cmds.mirrorJoint(a, mirrorYZ=True, mirrorBehavior=True, searchReplace=("L_", "R_"))
ikl = cmds.ikHandle(startJoint=a, endEffector=c, solver="ikRPsolver", n="L_arm_ik")[0]
ikr = cmds.ikHandle(startJoint="R_shoulder", endEffector="R_wrist", solver="ikRPsolver", n="R_arm_ik")[0]
cmds.move(6, 8, 1, ikl)
cmds.move(-6, 8, 1, ikr)
out_ws = [cmds.xform(j, q=True, ws=True, t=True) for j in (a, b, c, "R_shoulder", "R_elbow", "R_wrist")]
