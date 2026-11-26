"""Fields/Solvers > Create Passive Rigid Body (CreatePassiveRigidBody) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Create Passive Rigid Body']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(a)
mel.eval("CreatePassiveRigidBody")
out_rb = cmds.ls(type="rigidBody")
out_act = cmds.getAttr(out_rb[0] + ".active")
