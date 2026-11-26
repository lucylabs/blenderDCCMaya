"""Fields/Solvers > Set Rigid Body Collision (SetRigidBodyCollision) of two rigid cubes after Interpenetration."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Set Rigid Body Collision']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0.5, 0, 0, b)
cmds.rigidBody(a, active=True)
cmds.rigidBody(b, active=True)
cmds.select(a, b)
mel.eval("SetRigidBodyInterpenetration")
cmds.select(a, b)
mel.eval("SetRigidBodyCollision")
out_t = sorted(n for n in cmds.ls(transforms=True) if n not in ("persp", "top", "front", "side"))
out_rb = sorted(cmds.ls(type="rigidBody"))
