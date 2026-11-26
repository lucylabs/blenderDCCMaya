"""Skeleton > Mirror Joints across YZ, Behavior, L_ -> R_ (mirrorJoint -myz -mb -sr)."""
PARITY = {"issues": [140, 141], "tol": {}}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(2, 10, 0), n="L_shoulder")
j2 = cmds.joint(p=(5, 9, -1), n="L_elbow")
j3 = cmds.joint(p=(8, 9, 0), n="L_wrist")
cmds.joint(j1, e=True, orientJoint="xyz", secondaryAxisOrient="yup", children=True, zeroScaleOrient=True)

out_new = cmds.mirrorJoint(j1, mirrorYZ=True, mirrorBehavior=True, searchReplace=("L_", "R_"))
out_jo = [cmds.getAttr(j + ".jointOrient")[0] for j in out_new]
