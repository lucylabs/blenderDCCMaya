"""IK handle, rotate plane (ikRPsolver), handle moved up and forward: joint world positions."""
PARITY = {"issues": [181, 384], "tol": {}}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 10, 0))
j2 = cmds.joint(p=(0, 5, 1))
j3 = cmds.joint(p=(0, 0, 0))
cmds.joint(j1, e=True, orientJoint="xyz", secondaryAxisOrient="yup", children=True, zeroScaleOrient=True)

out_ik = cmds.ikHandle(startJoint=j1, endEffector=j3, solver="ikRPsolver")
cmds.move(1, 4, 2, out_ik[0])
out_ws = [cmds.xform(j, q=True, ws=True, t=True) for j in (j1, j2, j3)]
out_pv = cmds.getAttr(out_ik[0] + ".poleVector")[0]
