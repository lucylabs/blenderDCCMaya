"""IK rotate plane handle with twist 60 (setAttr ikHandle1.twist): joint world positions."""
PARITY = {"issues": [181], "tol": {}}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 10, 0))
j2 = cmds.joint(p=(0, 5, 1))
j3 = cmds.joint(p=(0, 0, 0))
cmds.joint(j1, e=True, orientJoint="xyz", secondaryAxisOrient="yup", children=True, zeroScaleOrient=True)

ik = cmds.ikHandle(startJoint=j1, endEffector=j3, solver="ikRPsolver")[0]
cmds.move(0, 2, 0, ik)
cmds.setAttr(ik + ".twist", 60)
out_ws = [cmds.xform(j, q=True, ws=True, t=True) for j in (j1, j2, j3)]
