"""Key > Bake Simulation of an IK-driven chain's joint rotations (1-10), then the IK handle deleted."""
PARITY = {"tol": {"angle": 1e-2}, "dump": ["joint_anim"]}

import maya.cmds as cmds

cmds.select(clear=True)
j1 = cmds.joint(p=(0, 0, 0))
j2 = cmds.joint(p=(0, 4, 0.5))
j3 = cmds.joint(p=(0, 8, 0))
ik = cmds.ikHandle(startJoint=j1, endEffector=j3, solver="ikRPsolver")[0]
cmds.setKeyframe(ik, attribute="translateZ", t=1, v=0)
cmds.setKeyframe(ik, attribute="translateZ", t=10, v=3)
cmds.bakeResults([j1, j2], t=(1, 10), simulation=True, attribute=["rx", "ry", "rz"])
cmds.delete(ik)
cmds.currentTime(6)
out_ws = [cmds.xform(j, q=True, ws=True, t=True) for j in (j1, j2, j3)]
