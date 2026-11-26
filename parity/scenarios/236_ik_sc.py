"""Skeleton > Create IK Handle, single chain (ikHandle -sol ikSCsolver), handle moved: joint world positions."""
PARITY = {"issues": [384, 385], "tol": {}}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 10, 0))
j2 = cmds.joint(p=(0, 5, 1))
j3 = cmds.joint(p=(0, 0, 0))
cmds.joint(j1, e=True, orientJoint="xyz", secondaryAxisOrient="yup", children=True, zeroScaleOrient=True)

out_ik = cmds.ikHandle(startJoint=j1, endEffector=j3, solver="ikSCsolver")
cmds.move(2, 3, 2, out_ik[0])
out_ws = [cmds.xform(j, q=True, ws=True, t=True) for j in (j1, j2, j3)]
