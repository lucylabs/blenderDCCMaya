"""Edit > Delete by Type > Rigid Bodies (DeleteRigidBodies) on one of two rigid-body cubes."""
PARITY = {'tol': {}, 'skip': ['uvs'], 'menu': ['Edit/Delete by Type/Rigid Bodies']}

import maya.cmds as cmds
import maya.mel as mel

a = cmds.polyCube(n="boxA")[0]
b = cmds.polyCube(n="boxB")[0]
cmds.move(0, 3, 0, b)
cmds.select(a, b)
mel.eval("CreateActiveRigidBody")
cmds.select(b)
mel.eval("DeleteRigidBodies")
out_n = len(cmds.ls(type="rigidBody"))
