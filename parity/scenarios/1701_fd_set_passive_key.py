"""Fields/Solvers > Set Passive Key (SetPassiveKey) at frame 5 on an active rigid body."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Set Passive Key']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(b)
mel.eval("CreateActiveRigidBody")
cmds.currentTime(5)
cmds.select(b)
mel.eval("SetPassiveKey")
rb = cmds.ls(type="rigidBody")[0]
out_keys = cmds.keyframe(rb + ".active", q=True, valueChange=True)
out_t = cmds.keyframe(rb + ".active", q=True, timeChange=True)
