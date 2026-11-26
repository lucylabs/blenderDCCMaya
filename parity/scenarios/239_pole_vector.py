"""Constrain > Pole Vector (poleVectorConstraint) of an RP handle to a locator, locator moved sideways."""
PARITY = {"issues": [168, 181], "tol": {}}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 10, 0))
j2 = cmds.joint(p=(0, 5, 1))
j3 = cmds.joint(p=(0, 0, 0))
cmds.joint(j1, e=True, orientJoint="xyz", secondaryAxisOrient="yup", children=True, zeroScaleOrient=True)

ik = cmds.ikHandle(startJoint=j1, endEffector=j3, solver="ikRPsolver")[0]
cmds.move(0, 2, 0, ik)
loc = cmds.spaceLocator(n="knee_pv")[0]
cmds.move(0, 5, 6, loc)
out_con = cmds.poleVectorConstraint(loc, ik)
cmds.move(4, 5, 4, loc)
out_ws = [cmds.xform(j, q=True, ws=True, t=True) for j in (j1, j2, j3)]
out_pv = cmds.getAttr(ik + ".poleVector")[0]
