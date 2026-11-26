"""Fields/Solvers > Create Active Rigid Body (CreateActiveRigidBody) on a selected cube."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Create Active Rigid Body']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(b)
mel.eval("CreateActiveRigidBody")
out_rb = cmds.ls(type="rigidBody")
out_act = cmds.getAttr(out_rb[0] + ".active")
out_solv = cmds.ls(type="rigidSolver")
