"""Orient Joint -oj none -ch (world orientation, zero joint orients) after an xyz orient."""
PARITY = {"issues": [141], "tol": {}}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
j2 = cmds.joint(p=(2, 3, 1))
j3 = cmds.joint(p=(5, 4, 0))
j4 = cmds.joint(p=(6, 2, -1))

cmds.joint(j1, e=True, orientJoint="xyz", secondaryAxisOrient="yup", children=True, zeroScaleOrient=True)
cmds.joint(j1, e=True, orientJoint="none", children=True, zeroScaleOrient=True)
out_jo = [cmds.getAttr(j + ".jointOrient")[0] for j in (j1, j2, j3, j4)]
