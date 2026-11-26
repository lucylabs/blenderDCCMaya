"""Fields/Solvers > Set Rigid Body Interpenetration (SetRigidBodyInterpenetration) on two rigid bodies."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Set Rigid Body Interpenetration']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(a, b)
mel.eval("CreateActiveRigidBody")
cmds.select(a, b)
mel.eval("SetRigidBodyInterpenetration")
out_ign = sorted(cmds.getAttr(r + ".ignore") for r in cmds.ls(type="rigidBody"))
out_c = cmds.ls(type="rigidConstraint")
