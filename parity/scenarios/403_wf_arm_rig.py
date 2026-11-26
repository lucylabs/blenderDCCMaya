"""Workflow: rig a 3-joint arm. Joints, orient xyz/yup, IK RP + pole vector, bind a cylinder (max 2 influences), set
weights with skinPercent, key the IK handle at 1 and 10, sample frame 5."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["skin"]}

import maya.cmds as cmds

arm = cmds.polyCylinder(r=0.5, h=10, sx=8, sy=10, n="arm_geo")[0]
cmds.rotate(0, 0, 90, arm)
cmds.move(5, 0, 0, arm)
cmds.makeIdentity(arm, apply=True, t=1, r=1, s=1)
cmds.select(clear=True)
sh = cmds.joint(p=(0, 0, 0), n="shoulder")
el = cmds.joint(p=(5, 0, -0.5), n="elbow")
wr = cmds.joint(p=(10, 0, 0), n="wrist")
cmds.joint(sh, e=True, orientJoint="xyz", secondaryAxisOrient="yup", children=True, zeroScaleOrient=True)
ik = cmds.ikHandle(startJoint=sh, endEffector=wr, solver="ikRPsolver", n="arm_ik")[0]
pv = cmds.spaceLocator(n="arm_pv")[0]
cmds.move(5, 0, -5, pv)
cmds.poleVectorConstraint(pv, ik)
sc = cmds.skinCluster(sh, el, wr, arm, toSelectedBones=True, maximumInfluences=2, n="arm_skin")[0]
cmds.skinPercent(sc, arm + ".vtx[40:47]", transformValue=[(el, 1.0)])
cmds.skinPercent(sc, arm + ".vtx[48:55]", transformValue=[(el, 0.5), (sh, 0.5)])
cmds.setKeyframe(ik, attribute=["translateX", "translateY", "translateZ"], t=1)
cmds.currentTime(10)
cmds.move(7, 3, 0, ik)
cmds.setKeyframe(ik, attribute=["translateX", "translateY", "translateZ"], t=10)
cmds.currentTime(5)
out_w = cmds.skinPercent(sc, arm + ".vtx[48]", q=True, value=True)
out_ws = [cmds.xform(j, q=True, ws=True, t=True) for j in (sh, el, wr)]
