"""Fields/Solvers > Set Active Key (SetActiveKey) at frame 5 on a passive rigid body."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Set Active Key']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(b)
mel.eval("CreatePassiveRigidBody")
cmds.currentTime(5)
cmds.select(b)
mel.eval("SetActiveKey")
rb = cmds.ls(type="rigidBody")[0]
out_keys = cmds.keyframe(rb + ".active", q=True, valueChange=True)
out_t = cmds.keyframe(rb + ".active", q=True, timeChange=True)
