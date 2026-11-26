"""Fields/Solvers > Create Hinge Constraint (CreateHingeConstraint) between two active rigid bodies."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Fields/Solvers/Create Hinge Constraint']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(a, b)
mel.eval("CreateActiveRigidBody")
cmds.select(a, b)
mel.eval("CreateHingeConstraint")
out_c = cmds.ls(type="rigidConstraint")
out_type = cmds.getAttr(out_c[0] + ".constraintType")
