"""Workflow: rig a leg with a single-chain IK. Hip/knee/ankle, IK SC, bind a box column, key the foot handle, sample."""
PARITY = {"tol": {}, "skip": ["uvs"], "dump": ["skin"]}

import maya.cmds as cmds

leg = cmds.polyCube(w=0.6, h=8, d=0.6, sy=8, n="leg_geo")[0]
cmds.move(0, 4, 0, leg)
cmds.makeIdentity(leg, apply=True, t=1)
cmds.select(clear=True)
hip = cmds.joint(p=(0, 8, 0), n="hip")
knee = cmds.joint(p=(0, 4, 0.5), n="knee")
ank = cmds.joint(p=(0, 0, 0), n="ankle")
cmds.joint(hip, e=True, orientJoint="xyz", secondaryAxisOrient="zup", children=True, zeroScaleOrient=True)
ik = cmds.ikHandle(startJoint=hip, endEffector=ank, solver="ikSCsolver", n="leg_ik")[0]
cmds.skinCluster(hip, knee, ank, leg, toSelectedBones=True, n="leg_skin")
cmds.setKeyframe(ik, attribute="translateY", t=1, v=0)
cmds.setKeyframe(ik, attribute="translateZ", t=1, v=0)
cmds.setKeyframe(ik, attribute="translateY", t=12, v=2)
cmds.setKeyframe(ik, attribute="translateZ", t=12, v=2)
cmds.currentTime(12)
out_ws = [cmds.xform(j, q=True, ws=True, t=True) for j in (hip, knee, ank)]
