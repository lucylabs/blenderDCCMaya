"""Fields/Solvers > Break Rigid Body Connections (BreakRigidBodyConnection) on an active rigid body."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Break Rigid Body Connections']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(b)
mel.eval("CreateActiveRigidBody")
cmds.select(b)
mel.eval("BreakRigidBodyConnection")
out_conn = sorted(set(cmds.listConnections(b, type="rigidBody") or []))
